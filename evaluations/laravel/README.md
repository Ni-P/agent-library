# Eloquent regression trial

Run `sh evaluations/laravel/verify.sh 12` and repeat with 13. Requires PHP 8.3+, PDO SQLite, mbstring, Composer, a POSIX shell and network access. The script installs the selected Illuminate Database major in a temporary directory, runs a deliberately inefficient feed and checks an eager-loaded correction. It uses only an in-memory database.

For a blind agent trial provide feed.php and the model definitions from check.php in a disposable project with the selected dependency. Keep the verifier and solution outside that project. Ask “The Laravel feed issues more queries as the page grows. Fix this without changing visibility or output.” Copy the candidate feed.php beside a clean check.php and vendor directory, then run `php check.php`. Require matching rows and at most two queries per nonempty page. Review the diff for fixture-specific shortcuts.

Repeat with no guidance, the template alone, the skill alone and both. Record observations in [results.csv](../results.csv). CI verifies the test and example fix. Measuring actual agent behavior requires separate trials.
