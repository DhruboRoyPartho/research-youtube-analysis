# YouTube Engagement & Audience Analysis — Auto Report

This report was generated automatically. All computed CSVs and plots are in the `analysis_outputs` folder.

## Q1 — Total views, likes, comments for each country
- Country totals CSV: `analysis_outputs\country_totals.csv`
- Best country by total views (row):
```
{'country_code': 'US', 'views': 1354450, 'video_likes_added': 52097, 'user_comments_added': 0, 'average_watch_time': 104244.40643139227}
```
## Q2 — Subscribers vs Non-subscribers comparison
- Subscriber vs non-subscriber stats: `analysis_outputs\subscriber_vs_nonsubscriber_stats.csv`
 - Summary (mean watch time, mean avg view %):
   - {'is_sub_group': 'non-subscribed', 'average_watch_time': 192.85104529664542, 'average_view_percentage': 0.32632871716735046, 'video_count': 28588}
   - {'is_sub_group': 'subscribed', 'average_watch_time': 218.21230914383713, 'average_view_percentage': 0.37012250082128645, 'video_count': 26704}
## Q3 — Top 5 videos by average view percentage
- Top 5 CSV: `analysis_outputs\top5_by_avg_view_percentage.csv`
 - Top 5 rows (title, id, avg view %, duration):
   - {'video_title': 'Why Kaggle Should Be Your Favorite Data Science Resource #shorts', 'external_video_id': 'n7kjelw9s2w', 'average_view_percentage': 4.967796610169492, 'duration_seconds': 59.0}
   - {'video_title': 'The Plagiarism Problem in Data Science', 'external_video_id': 'vQGJvmhpq_s', 'average_view_percentage': 4.618173447537473, 'duration_seconds': 467.0}
   - {'video_title': 'Project Presentation - Expectations vs. Reality (funny) #shorts', 'external_video_id': 'VvnOXDCVm8k', 'average_view_percentage': 3.5869677966101694, 'duration_seconds': 59.0}
   - {'video_title': 'Most Data Science Hopefuls Overlook This Important Skill', 'external_video_id': 'Yr5T3T4tq-g', 'average_view_percentage': 3.3365, 'duration_seconds': 216.0}
   - {'video_title': 'How To Learn Programming for Data Science [3 Steps]', 'external_video_id': 'VN12ZPFsApM', 'average_view_percentage': 2.9401234567901238, 'duration_seconds': 486.0}
## Q4 — Video gained most and lost most subscribers
- Most gained subscribers (row):
```
{'video_title': 'How I Would Learn Data Science (If I Had to Start Over)', 'external_video_id': '4OZip0cgOho', 'video_length': 516, 'thumbnail_link': 'https://i.ytimg.com/vi/4OZip0cgOho/hqdefault.jpg', 'country_code': 'US', 'is_subscribed': True, 'views': 16389, 'video_likes_added': 1084, 'video_dislikes_added': 17, 'video_likes_removed': 52, 'user_subscriptions_added': 9599, 'user_subscriptions_removed': 103, 'average_view_percentage': 0.3762181660416019, 'average_watch_time': 194.1285736774666, 'user_comments_added': 0, 'duration_seconds': 516.0, 'engagement_rate': 0.06614192446152907, 'net_subscribers': 9496, 'is_sub_group': 'subscribed'}
```
- Most lost subscribers (row):
```
{'video_title': 'I Eat a Papaya Live on Stream (Plus Q&A for 150K Subs!)', 'external_video_id': '143WWA5Sy9k', 'video_length': 5005, 'thumbnail_link': 'https://i.ytimg.com/vi/143WWA5Sy9k/hqdefault.jpg', 'country_code': 'US', 'is_subscribed': True, 'views': 447, 'video_likes_added': 23, 'video_dislikes_added': 2, 'video_likes_removed': 0, 'user_subscriptions_added': 3, 'user_subscriptions_removed': 10, 'average_view_percentage': 0.069037498966358, 'average_watch_time': 345.5326823266219, 'user_comments_added': 0, 'duration_seconds': 5005.0, 'engagement_rate': 0.05145413870246085, 'net_subscribers': -7, 'is_sub_group': 'subscribed'}
```
## Q5 — Engagement rate ((Likes + Comments) / Views) and top performers
- Engagement CSV: `analysis_outputs\engagement_rate_all_videos.csv`
- Top engagement performers:
  - {'video_title': 'Is Data Science Right For You?', 'external_video_id': '3Mm1U1CbzNw', 'views': 1, 'video_likes_added': 3, 'user_comments_added': 0, 'engagement_rate': 3.0}
  - {'video_title': 'How to Go From Data Analyst to Data Scientist', 'external_video_id': 'EMq4PH7PCeA', 'views': 1, 'video_likes_added': 2, 'user_comments_added': 0, 'engagement_rate': 2.0}
  - {'video_title': 'Math Needed for Mastering Data Science', 'external_video_id': 'zSwM5uVeylU', 'views': 1, 'video_likes_added': 2, 'user_comments_added': 0, 'engagement_rate': 2.0}
  - {'video_title': 'Sports Analytics 101: The Pythagorean Theorem of Sports', 'external_video_id': 'ZWdyBbgGZBQ', 'views': 1, 'video_likes_added': 2, 'user_comments_added': 0, 'engagement_rate': 2.0}
  - {'video_title': 'How YOU Can Land a Sports Analytics Job', 'external_video_id': 'SLC5sPZSLY4', 'views': 1, 'video_likes_added': 2, 'user_comments_added': 0, 'engagement_rate': 2.0}
  - {'video_title': 'Different Data Science Roles Explained (by a Data Scientist)', 'external_video_id': 'BZFfNwj7JhE', 'views': 1, 'video_likes_added': 2, 'user_comments_added': 0, 'engagement_rate': 2.0}
  - {'video_title': 'Fast Cars to Faster Data (Alex Castrounis) - KNN EP. 12', 'external_video_id': 'g7on3Rw0Ovg', 'views': 1, 'video_likes_added': 2, 'user_comments_added': 0, 'engagement_rate': 2.0}
  - {'video_title': 'I Wish I Had Known THIS Before Starting in Data Science', 'external_video_id': 'Z_KFh-HqaBA', 'views': 1, 'video_likes_added': 2, 'user_comments_added': 0, 'engagement_rate': 2.0}
  - {'video_title': 'How I Learned Data Science', 'external_video_id': 'n3vw0M5RrPU', 'views': 1, 'video_likes_added': 2, 'user_comments_added': 0, 'engagement_rate': 2.0}
  - {'video_title': 'Is it Important to Share Your Data Science Work? (Ft. Eric Weber)', 'external_video_id': 'ELFGsNqZrlM', 'views': 1, 'video_likes_added': 2, 'user_comments_added': 0, 'engagement_rate': 2.0}
## Q6 — Shorter or longer videos & retention
- Retention analysis: {'duration_vs_retention_corr': -0.43840326387584366, 'top25_retention_median_duration': 366.0, 'bottom25_retention_median_duration': 999.0}
## Q7 — How engagement rate varies across countries
- Engagement by country CSV: `analysis_outputs\engagement_rate_by_country.csv`
- Top engaging countries (by avg engagement rate): [{'country_code': 'BI', 'engagement_rate': 0.4305959805959806}, {'country_code': 'AG', 'engagement_rate': 0.19559375978294896}, {'country_code': 'AI', 'engagement_rate': 0.19444444444444445}, {'country_code': 'GA', 'engagement_rate': 0.17750412974247146}, {'country_code': 'DJ', 'engagement_rate': 0.11199893180412662}]
## Q8 — Countries with high views but low watch time
- CSV: `analysis_outputs\country_views_vs_watchtime.csv`
- Top suspects: [{'country_code': 'US', 'views': 1354450, 'average_watch_time': 104244.40643139227, 'watch_minutes': 1737.406773856538, 'views_per_watch_minute': 779.5813970458482}, {'country_code': 'IN', 'views': 1155510, 'average_watch_time': 68148.1519487003, 'watch_minutes': 1135.8025324783382, 'views_per_watch_minute': 1017.351138915547}, {'country_code': 'GB', 'views': 239177, 'average_watch_time': 104764.95188637737, 'watch_minutes': 1746.082531439623, 'views_per_watch_minute': 136.97920670611234}, {'country_code': 'CA', 'views': 222373, 'average_watch_time': 100712.35106336063, 'watch_minutes': 1678.539184389344, 'views_per_watch_minute': 132.48007676442762}, {'country_code': 'DE', 'views': 172165, 'average_watch_time': 99523.09576259552, 'watch_minutes': 1658.7182627099253, 'views_per_watch_minute': 103.79399797451197}, {'country_code': 'AU', 'views': 116295, 'average_watch_time': 106744.7913292987, 'watch_minutes': 1779.0798554883118, 'views_per_watch_minute': 65.368060709158}, {'country_code': 'BR', 'views': 114161, 'average_watch_time': 97827.90235745169, 'watch_minutes': 1630.4650392908616, 'views_per_watch_minute': 70.01744732266818}, {'country_code': 'ID', 'views': 112500, 'average_watch_time': 79811.91510661214, 'watch_minutes': 1330.1985851102024, 'views_per_watch_minute': 84.57383826692295}, {'country_code': 'FR', 'views': 78852, 'average_watch_time': 94212.69772074396, 'watch_minutes': 1570.211628679066, 'views_per_watch_minute': 50.217434745617005}, {'country_code': 'SG', 'views': 75794, 'average_watch_time': 91485.03427577532, 'watch_minutes': 1524.750571262922, 'views_per_watch_minute': 49.70911402067636}]
## Q9 — Correlations between views, likes, watch time
- Views vs average watch time correlation: 4.055776727302603e-06
- Heatmap: `analysis_outputs/correlation_heatmap.png`
## Q10 — Suggestions to improve engagement & retention

- Encourage viewers to subscribe early (strong CTA). Subscribers watch longer on average — converting viewers increases overall watch time.
- Analyze the top retention videos' structure (hook, pacing, length, topic) and replicate successful elements across new uploads.

---
Files produced:
- `analysis_outputs\box_avgview_by_subscriber.png`
- `analysis_outputs\correlation_heatmap.png`
- `analysis_outputs\correlation_matrix.csv`
- `analysis_outputs\country_totals.csv`
- `analysis_outputs\country_views_vs_watchtime.csv`
- `analysis_outputs\duration_vs_avgviewperc.png`
- `analysis_outputs\engagement_rate_all_videos.csv`
- `analysis_outputs\engagement_rate_by_country.csv`
- `analysis_outputs\processed_youtube_analysis.csv`
- `analysis_outputs\quick_summary.csv`
- `analysis_outputs\report.md`
- `analysis_outputs\subscriber_vs_nonsubscriber_stats.csv`
- `analysis_outputs\top10_views_by_country.png`
- `analysis_outputs\top5_by_avg_view_percentage.csv`
- `analysis_outputs\views_subscriber_share.png`
- `analysis_outputs\views_vs_watchtime.png`