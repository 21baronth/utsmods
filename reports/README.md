# Public bug reports

The current GitHub fallback remains in place until reports/public.json is provisioned. Run python reports/setup.py once from the project root with a signed-in Wrangler 4 and GitHub CLI. Choose an unused utsmods-reports Worker name on the intended account. Setup creates a Turnstile widget, deploys a SQLite Durable Object, sets the GitHub Actions secret and copies the workflow into place. Commit the generated public configuration and workflow together after checking /health. Never commit tokens or widget secrets.

The Worker validates Turnstile, checks the hostname and action, and limits reports to four per IP per hour and forty total per hour. Hashed rate-limit records are removed during subsequent submissions after one hour. The queue stores up to 200 reports. A scheduled workflow checks every 15 minutes and creates at most five issues per run using its short-lived repository token. Reports leave the queue after acknowledgment. Run the workflow manually to check for pending reports. Contact handles and screenshot URLs are public. There is no file storage or private contact channel.

Use wrangler deploy --config reports/wrangler.jsonc for subsequent Worker code updates. To disable intake, remove the public configuration and redeploy Pages. Keep the workflow and configuration available until queued reports have been processed.
