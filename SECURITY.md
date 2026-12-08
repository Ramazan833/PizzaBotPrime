# Local bot configuration

Copy `.env.example` to `.env` and set `TOKEN` to a new BotFather token. Keep `.env` local or inject the token from the deployment secret store.

With both database variables empty, the bot uses `my_base.db`. On first run it copies the packaged SQLite catalog, which contains no user or cart rows. Existing local databases are reused. Before pulling this change into an existing deployment, back up its database outside the Git checkout, since Git removes the previously tracked file on checkout. Restore the backup as a local file after updating. To use another SQLite database set `DB_LITE`. To opt in to PostgreSQL set `DB_URL` and leave `DB_LITE` empty.

Install the optional local secret scan with `pre-commit install` after installing pre-commit and Go. The hook scans staged changes with Gitleaks and redacts its output.
