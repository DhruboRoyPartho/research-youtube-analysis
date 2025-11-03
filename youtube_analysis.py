########################################
# YouTube Engagement & Audience Analysis
# Author: Tanusree Barman
# Date: 03-11-2025
# Version: 1.0.0
########################################

import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from textwrap import dedent

# ---------- CONFIG ----------
CSV_PATH = "YouTube Engagement & Audience Analysis.csv"
OUT_DIR = "analysis_outputs"
os.makedirs(OUT_DIR, exist_ok=True)
REPORT_MD = os.path.join(OUT_DIR, "report.md")
PROCESSED_CSV = os.path.join(OUT_DIR, "processed_youtube_analysis.csv")
# ----------------------------

def load_and_normalize(path):
    df = pd.read_csv(path)
    # Safe mapping
    mapping_guesses = {
        'Video Title':'video_title',
        'External Video ID':'external_video_id',
        'Video Length':'video_length',
        'Thumbnail link':'thumbnail_link',
        'Country Code':'country_code',
        'Is Subscribed':'is_subscribed',
        'Views':'views',
        'Video Likes Added':'video_likes_added',
        'Video Dislikes Added':'video_dislikes_added',
        'Video Likes Removed':'video_likes_removed',
        'User Subscriptions Added':'user_subscriptions_added',
        'User Subscriptions Removed':'user_subscriptions_removed',
        'Average View Percentage':'average_view_percentage',
        'Average Watch Time':'average_watch_time',
        'User Comments Added':'user_comments_added'
    }
    # Rename dict by matching case-insensitively
    rename_dict = {}
    for orig, new in mapping_guesses.items():
        for c in df.columns:
            if c.strip().lower() == orig.strip().lower():
                rename_dict[c] = new
                break
    df = df.rename(columns=rename_dict)
    return df

def parse_duration_to_seconds(x):
    try:
        if pd.isna(x):
            return np.nan
        s = str(x).strip()
        if ':' in s:
            parts = [float(p) for p in s.split(':')]
            if len(parts) == 3:
                return parts[0]*3600 + parts[1]*60 + parts[2]
            elif len(parts) == 2:
                return parts[0]*60 + parts[1]
        return float(s)
    except:
        return np.nan

def safe_to_numeric_series(s):
    return pd.to_numeric(s, errors='coerce')

def ensure_numeric_columns(df):
    for c in ['views','video_likes_added','user_comments_added','user_subscriptions_added','user_subscriptions_removed','average_view_percentage','average_watch_time']:
        if c in df.columns:
            df[c] = safe_to_numeric_series(df[c])

def compute_engagement_rate(df):
    if set(['views','video_likes_added','user_comments_added']).issubset(df.columns):
        views = df['views'].replace({0: np.nan})
        eng = (df['video_likes_added'].fillna(0) + df['user_comments_added'].fillna(0)) / views
        df['engagement_rate'] = eng
    else:
        df['engagement_rate'] = np.nan
    return df

def compute_net_subscribers(df):
    if set(['user_subscriptions_added','user_subscriptions_removed']).issubset(df.columns):
        df['net_subscribers'] = df['user_subscriptions_added'].fillna(0) - df['user_subscriptions_removed'].fillna(0)
    else:
        df['net_subscribers'] = np.nan
    return df

def safe_dropna_for_plot(x, y, require_positive_x_for_log=True):
    x = pd.to_numeric(x, errors='coerce')
    y = pd.to_numeric(y, errors='coerce')
    mask = x.notna() & y.notna()
    if require_positive_x_for_log:
        mask = mask & (x > 0)
    return x[mask], y[mask]

def save_dataframe(df, name):
    path = os.path.join(OUT_DIR, name)
    df.to_csv(path, index=False)
    return path

def generate_plots(df):
    plots = {}
    # 1 - Bar chart: total views by country (top 10)
    if 'country_code' in df.columns and 'views' in df.columns:
        ct = df.groupby('country_code', dropna=True).agg({'views':'sum','video_likes_added':'sum','user_comments_added':'sum','average_watch_time':'sum'}).reset_index().sort_values('views', ascending=False)
        plots['country_totals_csv'] = save_dataframe(ct, "country_totals.csv")

        top10 = ct.head(10)
        plt.figure(figsize=(10,5))
        sns.barplot(data=top10, x='country_code', y='views')
        plt.title('Top 10 Countries by Total Views')
        plt.ylabel('Total Views')
        plt.xlabel('Country')
        p = os.path.join(OUT_DIR, 'top10_views_by_country.png')
        plt.tight_layout(); plt.savefig(p); plt.close()
        plots['top10_views_by_country'] = p

    # 2 - Pie chart: subscribers vs non-subscribers view share
    if 'is_subscribed' in df.columns and 'views' in df.columns:
        is_sub = df['is_subscribed'].astype(str).str.strip().str.lower()
        map_to = is_sub.map(lambda v: 'subscribed' if v in ['1','true','yes','y','t'] else ('non-subscribed' if v in ['0','false','no','n','f'] else 'unknown'))
        df['is_sub_group'] = map_to
        pie = df.groupby('is_sub_group', dropna=False)['views'].sum().reset_index()
        pie = pie[pie['is_sub_group'] != 'unknown']  # optional: drop unknown if any
        plt.figure(figsize=(6,6))
        plt.pie(pie['views'], labels=pie['is_sub_group'], autopct='%1.1f%%')
        plt.title('Views: Subscribers vs Non-subscribers')
        p = os.path.join(OUT_DIR, 'views_subscriber_share.png')
        plt.tight_layout(); plt.savefig(p); plt.close()
        plots['views_subscriber_share'] = p

    # 3 - Heatmap correlation between metrics
    corr_cols = [c for c in ['views','video_likes_added','user_comments_added','average_watch_time','average_view_percentage'] if c in df.columns]
    if len(corr_cols) >= 2:
        corr = df[corr_cols].astype(float).corr()
        plt.figure(figsize=(6,5))
        sns.heatmap(corr, annot=True, fmt=".2f", cmap='vlag', center=0)
        plt.title('Correlation matrix')
        p = os.path.join(OUT_DIR, 'correlation_heatmap.png')
        plt.tight_layout(); plt.savefig(p); plt.close()
        plots['correlation_heatmap'] = p
        plots['correlation_csv'] = save_dataframe(corr.reset_index(), 'correlation_matrix.csv')

    # 4 - Scatter: views vs average watch time (use average_watch_time)
    if 'views' in df.columns and 'average_watch_time' in df.columns:
        x, y = safe_dropna_for_plot(df['views'], df['average_watch_time'], require_positive_x_for_log=True)
        if len(x) > 0:
            plt.figure(figsize=(7,5))
            plt.scatter(x, y, alpha=0.5, s=10)
            plt.xscale('log')
            plt.xlabel('Views (log scale)')
            plt.ylabel('Average watch time (seconds)')
            plt.title('Views vs Average Watch Time')
            p = os.path.join(OUT_DIR, 'views_vs_watchtime.png')
            plt.tight_layout(); plt.savefig(p); plt.close()
            plots['views_vs_watchtime'] = p
        else:
            x2, y2 = safe_dropna_for_plot(df['views'], df['average_watch_time'], require_positive_x_for_log=False)
            if len(x2) > 0:
                plt.figure(figsize=(7,5))
                plt.scatter(x2, y2, alpha=0.5, s=10)
                plt.xlabel('Views')
                plt.ylabel('Average watch time (seconds)')
                plt.title('Views vs Average Watch Time (linear)')
                p = os.path.join(OUT_DIR, 'views_vs_watchtime_linear.png')
                plt.tight_layout(); plt.savefig(p); plt.close()
                plots['views_vs_watchtime_linear'] = p

    # 5 - Boxplot: average_view_percentage by subscription status
    if 'average_view_percentage' in df.columns and 'is_sub_group' in df.columns:
        plt.figure(figsize=(6,4))
        sns.boxplot(data=df[df['is_sub_group'].isin(['subscribed','non-subscribed'])], x='is_sub_group', y='average_view_percentage')
        plt.title('Average view % by subscription status')
        plt.xlabel('Subscription status')
        plt.ylabel('Average view %')
        p = os.path.join(OUT_DIR, 'box_avgview_by_subscriber.png')
        plt.tight_layout(); plt.savefig(p); plt.close()
        plots['box_avgview_by_subscriber'] = p

    # 6 - Duration vs average view percentage scatter
    if 'duration_seconds' in df.columns and 'average_view_percentage' in df.columns:
        x, y = safe_dropna_for_plot(df['duration_seconds'], df['average_view_percentage'], require_positive_x_for_log=True)
        if len(x) > 0:
            plt.figure(figsize=(7,5))
            plt.scatter(x, y, alpha=0.4, s=10)
            plt.xscale('log')
            plt.xlabel('Duration (seconds, log scale)')
            plt.ylabel('Average view %')
            plt.title('Duration vs Average view %')
            p = os.path.join(OUT_DIR, 'duration_vs_avgviewperc.png')
            plt.tight_layout(); plt.savefig(p); plt.close()
            plots['duration_vs_avgviewperc'] = p

    return plots

def answer_questions_and_save(df):
    answers = {}
    # Q1: total views, likes, comments per country => which country performs best?
    if 'country_code' in df.columns and 'views' in df.columns:
        country_totals = df.groupby('country_code', dropna=True).agg({
            'views':'sum',
            'video_likes_added':'sum',
            'user_comments_added':'sum',
            'average_watch_time':'sum'
        }).reset_index().sort_values('views', ascending=False)
        save_dataframe(country_totals, "country_totals.csv")
        best_country_row = country_totals.iloc[0].to_dict() if not country_totals.empty else {}
        answers['q1_country_totals_path'] = os.path.join(OUT_DIR, "country_totals.csv")
        answers['q1_best_country'] = best_country_row

    # Q2: compare average watch time and view % between subscribers and non-subscribers
    if 'is_sub_group' in df.columns:
        subs_comp = df[df['is_sub_group'].isin(['subscribed','non-subscribed'])].groupby('is_sub_group').agg({
            'average_watch_time':'mean',
            'average_view_percentage':'mean',
            'views':'count'
        }).rename(columns={'views':'video_count'}).reset_index()
        save_dataframe(subs_comp, 'subscriber_vs_nonsubscriber_stats.csv')
        answers['q2_subs_stats_path'] = os.path.join(OUT_DIR, 'subscriber_vs_nonsubscriber_stats.csv')
        answers['q2_subs_stats'] = subs_comp.to_dict(orient='records')

    # Q3: top 5 videos with highest avg view percentage
    if 'average_view_percentage' in df.columns:
        top5 = df.sort_values('average_view_percentage', ascending=False).head(5)
        save_dataframe(top5, 'top5_by_avg_view_percentage.csv')
        answers['q3_top5_path'] = os.path.join(OUT_DIR, 'top5_by_avg_view_percentage.csv')
        answers['q3_top5'] = top5[['video_title','external_video_id','average_view_percentage','duration_seconds']].head(5).to_dict(orient='records')

    # Q4: video gained most and lost most subscribers
    if 'net_subscribers' in df.columns:
        mg = df.loc[df['net_subscribers'].idxmax()].to_dict() if df['net_subscribers'].notna().any() else {}
        ml = df.loc[df['net_subscribers'].idxmin()].to_dict() if df['net_subscribers'].notna().any() else {}
        answers['q4_most_gained'] = mg
        answers['q4_most_lost'] = ml

    # Q5: engagement rate for each video and top performers
    if 'engagement_rate' in df.columns:
        ers = df[['video_title','external_video_id','views','video_likes_added','user_comments_added','engagement_rate']].copy()
        save_dataframe(ers.sort_values('engagement_rate', ascending=False), 'engagement_rate_all_videos.csv')
        answers['q5_engagement_csv'] = os.path.join(OUT_DIR, 'engagement_rate_all_videos.csv')
        answers['q5_top_engagers'] = ers.sort_values('engagement_rate', ascending=False).head(10).to_dict(orient='records')

    # Q6: analyze whether shorter or longer videos have higher retention
    # compute median duration for top/bottom retention groups
    retention_analysis = {}
    if 'duration_seconds' in df.columns and 'average_view_percentage' in df.columns:
        df_dur = df[['duration_seconds','average_view_percentage']].dropna()
        # compute correlation between duration and average_view_percentage
        if len(df_dur) > 0:
            corr = df_dur['duration_seconds'].corr(df_dur['average_view_percentage'])
            retention_analysis['duration_vs_retention_corr'] = float(corr) if not np.isnan(corr) else None
            # compare medians: top 25% retention vs bottom 25%
            q75 = df_dur['average_view_percentage'].quantile(0.75)
            q25 = df_dur['average_view_percentage'].quantile(0.25)
            top_dur_median = df_dur[df_dur['average_view_percentage'] >= q75]['duration_seconds'].median()
            bot_dur_median = df_dur[df_dur['average_view_percentage'] <= q25]['duration_seconds'].median()
            retention_analysis['top25_retention_median_duration'] = float(top_dur_median) if not np.isnan(top_dur_median) else None
            retention_analysis['bottom25_retention_median_duration'] = float(bot_dur_median) if not np.isnan(bot_dur_median) else None
    answers['q6_retention_analysis'] = retention_analysis

    # Q7: engagement rate varies across countries (average)
    if 'country_code' in df.columns and 'engagement_rate' in df.columns:
        eng_by_country = df.groupby('country_code', dropna=True)['engagement_rate'].mean().reset_index().sort_values('engagement_rate', ascending=False)
        save_dataframe(eng_by_country, 'engagement_rate_by_country.csv')
        answers['q7_engagement_by_country_path'] = os.path.join(OUT_DIR, 'engagement_rate_by_country.csv')
        answers['q7_top5_engaging_countries'] = eng_by_country.head(5).to_dict(orient='records')

    # Q8: identify countries with high views but low watch time (views per watch-minute)
    if 'country_code' in df.columns and 'views' in df.columns and 'average_watch_time' in df.columns:
        ct = df.groupby('country_code', dropna=True).agg({'views':'sum','average_watch_time':'sum'}).reset_index()
        ct['watch_minutes'] = ct['average_watch_time'] / 60.0
        ct['views_per_watch_minute'] = ct.apply(lambda r: r['views'] / r['watch_minutes'] if r['watch_minutes']>0 else np.nan, axis=1)
        ct_sorted = ct.sort_values(['views','views_per_watch_minute'], ascending=[False, True])
        save_dataframe(ct_sorted, 'country_views_vs_watchtime.csv')
        answers['q8_high_views_low_watch_path'] = os.path.join(OUT_DIR, 'country_views_vs_watchtime.csv')
        answers['q8_top_suspect_countries'] = ct_sorted.head(10).to_dict(orient='records')

    # Q9: correlations (already computed in generate_plots), include summary
    if 'views' in df.columns and 'average_watch_time' in df.columns:
        corr_vw = df[['views','average_watch_time']].astype(float).corr().iloc[0,1]
        answers['q9_views_watchtime_corr'] = float(corr_vw) if not np.isnan(corr_vw) else None

    # Q10: Options to improve engagement & retention
    suggestions = []
    # Option 1: if subscribers watch more
    try:
        subs_stats_df = pd.read_csv(os.path.join(OUT_DIR, 'subscriber_vs_nonsubscriber_stats.csv')) if os.path.exists(os.path.join(OUT_DIR, 'subscriber_vs_nonsubscriber_stats.csv')) else None
        if subs_stats_df is not None and 'average_watch_time' in subs_stats_df.columns:
            try:
                subscribed_watch = subs_stats_df.loc[subs_stats_df['is_sub_group']=='subscribed','average_watch_time'].values
                nonsub_watch = subs_stats_df.loc[subs_stats_df['is_sub_group']=='non-subscribed','average_watch_time'].values
                if len(subscribed_watch)>0 and len(nonsub_watch)>0 and subscribed_watch[0] > nonsub_watch[0]:
                    suggestions.append("Encourage viewers to subscribe early (strong CTA). Subscribers watch longer on average — converting viewers increases overall watch time.")
            except Exception:
                pass
    except Exception:
        pass

    # Option 2: based on high views but low watch countries
    try:
        ct_sorted = pd.read_csv(os.path.join(OUT_DIR, 'country_views_vs_watchtime.csv')) if os.path.exists(os.path.join(OUT_DIR,'country_views_vs_watchtime.csv')) else None
        if ct_sorted is not None:
            high_views_low_watch = ct_sorted[(ct_sorted['views'] >= ct_sorted['views'].quantile(0.75)) & (ct_sorted['views_per_watch_minute'] <= ct_sorted['views_per_watch_minute'].quantile(0.25))]
            if len(high_views_low_watch) > 0:
                suggestions.append("For countries with high views but low watch time, test shorter intros, localized titles/thumbnails, or pinned timestamps to improve relevance.")
    except Exception:
        pass

    # Option 3: replicate high retention video features
    try:
        top5df = pd.read_csv(os.path.join(OUT_DIR,'top5_by_avg_view_percentage.csv')) if os.path.exists(os.path.join(OUT_DIR,'top5_by_avg_view_percentage.csv')) else None
        if top5df is not None and len(top5df) > 0:
            suggestions.append("Analyze the top retention videos' structure (hook, pacing, length, topic) and replicate successful elements across new uploads.")
    except Exception:
        pass

    if not suggestions:
        suggestions = [
            "Add clear early CTAs to increase subscription conversion.",
            "Test shorter intros and localized thumbnails for underperforming countries.",
            "Study high-retention videos and replicate their structure."
        ]
    answers['q10_suggestions'] = suggestions

    # Saving summary JSON/CSV
    try:
        summary_df = pd.DataFrame({
            'question': ['q1_best_country','q2_subs_stats','q3_top5','q4_most_gained','q4_most_lost','q5_top_engagers','q6_retention_analysis','q7_top5_engaging_countries','q8_top_suspect_countries','q9_views_watchtime_corr'],
            'summary': [
                str(answers.get('q1_best_country',{})),
                str(answers.get('q2_subs_stats',[])),
                str(answers.get('q3_top5',[])),
                str(answers.get('q4_most_gained',{})),
                str(answers.get('q4_most_lost',{})),
                str(answers.get('q5_top_engagers',[])),
                str(answers.get('q6_retention_analysis',{})),
                str(answers.get('q7_top5_engaging_countries',[])),
                str(answers.get('q8_top_suspect_countries',[])),
                str(answers.get('q9_views_watchtime_corr', None))
            ]
        })
        summary_df.to_csv(os.path.join(OUT_DIR,'quick_summary.csv'), index=False)
        answers['summary_csv'] = os.path.join(OUT_DIR,'quick_summary.csv')
    except Exception:
        pass

    return answers

def create_markdown_report(answers):
    def fmt(v):
        return dedent(str(v)).strip()

    lines = []
    lines.append("# YouTube Engagement & Audience Analysis — Auto Report")
    lines.append("")
    lines.append("This report was generated automatically. All computed CSVs and plots are in the `analysis_outputs` folder.")
    lines.append("")

    # Q1
    lines.append("## Q1 — Total views, likes, comments for each country")
    if 'q1_country_totals_path' in answers:
        lines.append(f"- Country totals CSV: `{answers['q1_country_totals_path']}`")
        lines.append(f"- Best country by total views (row):\n```\n{fmt(answers.get('q1_best_country',{}))}\n```")
    else:
        lines.append("- Country totals not available (missing country or views column).")

    # Q2
    lines.append("## Q2 — Subscribers vs Non-subscribers comparison")
    if 'q2_subs_stats_path' in answers:
        lines.append(f"- Subscriber vs non-subscriber stats: `{answers['q2_subs_stats_path']}`")
        lines.append(" - Summary (mean watch time, mean avg view %):")
        for row in answers.get('q2_subs_stats',[]):
            lines.append(f"   - {row}")
    else:
        lines.append("- Not available.")

    # Q3
    lines.append("## Q3 — Top 5 videos by average view percentage")
    if 'q3_top5_path' in answers:
        lines.append(f"- Top 5 CSV: `{answers['q3_top5_path']}`")
        lines.append(" - Top 5 rows (title, id, avg view %, duration):")
        for r in answers.get('q3_top5',[]):
            lines.append(f"   - {r}")
    else:
        lines.append("- Not available.")

    # Q4
    lines.append("## Q4 — Video gained most and lost most subscribers")
    lines.append(f"- Most gained subscribers (row):\n```\n{fmt(answers.get('q4_most_gained',{}))}\n```")
    lines.append(f"- Most lost subscribers (row):\n```\n{fmt(answers.get('q4_most_lost',{}))}\n```")

    # Q5
    lines.append("## Q5 — Engagement rate ((Likes + Comments) / Views) and top performers")
    lines.append(f"- Engagement CSV: `{answers.get('q5_engagement_csv','N/A')}`")
    lines.append("- Top engagement performers:")
    for r in answers.get('q5_top_engagers',[]):
        lines.append(f"  - {r}")

    # Q6
    lines.append("## Q6 — Shorter or longer videos & retention")
    lines.append(f"- Retention analysis: {answers.get('q6_retention_analysis',{})}")

    # Q7
    lines.append("## Q7 — How engagement rate varies across countries")
    lines.append(f"- Engagement by country CSV: `{answers.get('q7_engagement_by_country_path','N/A')}`")
    lines.append(f"- Top engaging countries (by avg engagement rate): {answers.get('q7_top5_engaging_countries',[])}")

    # Q8
    lines.append("## Q8 — Countries with high views but low watch time")
    lines.append(f"- CSV: `{answers.get('q8_high_views_low_watch_path','N/A')}`")
    lines.append(f"- Top suspects: {answers.get('q8_top_suspect_countries',[])}")

    # Q9
    lines.append("## Q9 — Correlations between views, likes, watch time")
    lines.append(f"- Views vs average watch time correlation: {answers.get('q9_views_watchtime_corr', 'N/A')}")
    lines.append("- Heatmap: `analysis_outputs/correlation_heatmap.png`")

    # Q10
    lines.append("## Q10 — Suggestions to improve engagement & retention")
    lines.append("")
    for s in answers.get('q10_suggestions', []):
        lines.append(f"- {s}")

    # Footer
    lines.append("")
    lines.append("---")
    lines.append("Files produced:")
    out_files = sorted(os.listdir(OUT_DIR))
    for f in out_files:
        lines.append(f"- `{os.path.join(OUT_DIR,f)}`")

    # Writing report
    with open(REPORT_MD, 'w', encoding='utf-8') as f:
        f.write("\n".join(lines))

    return REPORT_MD

def main():
    print("Loading dataset...")
    if not os.path.exists(CSV_PATH):
        print(f"ERROR: CSV file not found at {CSV_PATH}. Place the dataset in the same folder and retry.")
        return

    df = load_and_normalize(CSV_PATH)
    ensure_numeric_columns(df)
    if 'video_length' in df.columns:
        df['duration_seconds'] = df['video_length'].apply(parse_duration_to_seconds)
    df = compute_engagement_rate(df)
    df = compute_net_subscribers(df)

    df = df.replace({pd.NA: np.nan})

    # Saving processed CSV
    df.to_csv(PROCESSED_CSV, index=False)
    print("Saved processed CSV:", PROCESSED_CSV)

    # Plots Generation
    print("Generating plots...")
    plots = generate_plots(df)
    print("Plots generated:", list(plots.keys()))

    # Answer practical questions and save intermediate tables
    print("Computing question answers...")
    answers = answer_questions_and_save(df)

    # Save top5 CSV if not created earlier
    if 'q3_top5_path' not in answers and 'average_view_percentage' in df.columns:
        top5 = df.sort_values('average_view_percentage', ascending=False).head(5)
        pth = save_dataframe(top5, 'top5_by_avg_view_percentage.csv')
        answers['q3_top5_path'] = pth

    # Create markdown report
    print("Creating markdown report...")
    report_path = create_markdown_report(answers)
    print("Report generated at:", report_path)

    print("Analysis complete. All outputs are in the folder:", OUT_DIR)
    print("Open the report:", report_path)

if __name__ == "__main__":
    main()
