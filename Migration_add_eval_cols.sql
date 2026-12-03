-- Run once against your existing database.
ALTER TABLE llm_requests ADD COLUMN IF NOT EXISTS passed BOOLEAN;
ALTER TABLE llm_requests ADD COLUMN IF NOT EXISTS failure_type VARCHAR(30);
ALTER TABLE llm_requests ADD COLUMN IF NOT EXISTS truncated BOOLEAN;

-- Old rows have no evaluation. Either delete them and re-run the suite,
-- or leave them (they show as NULL and the view below ignores them):
-- TRUNCATE llm_requests;

-- Use this view as a Power BI source.
CREATE OR REPLACE VIEW category_summary AS
SELECT
    category,
    COUNT(*) AS total_requests,
    COUNT(*) FILTER (WHERE passed) AS passed_count,
    ROUND(100.0 * COUNT(*) FILTER (WHERE NOT passed) / COUNT(*), 1) AS failure_rate_pct,
    ROUND(AVG(latency_seconds), 2) AS avg_latency_seconds,
    ROUND(AVG(output_tokens), 1) AS avg_output_tokens,
    COUNT(*) FILTER (WHERE truncated) AS truncated_count
FROM llm_requests
WHERE passed IS NOT NULL
GROUP BY category;