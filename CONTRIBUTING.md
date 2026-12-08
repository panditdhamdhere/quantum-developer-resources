# Contributing

Contributions from newcomers and experienced quantum developers are welcome.

## Suggest a resource

Open a [resource suggestion](https://github.com/panditdhamdhere/quantum-developer-resources/issues/new/choose) or pull request with:

- Title and canonical URL.
- Topic and intended level (beginner, intermediate, or advanced).
- Format, prerequisites, and whether an account, payment, or hardware access is required.
- One sentence explaining what a learner can do after using it.
- Date you checked the link.

Prefer original, maintained sources with hands-on exercises. Avoid duplicate entries, broken links, pirated copies, paywalled material without a clear label, and claims of quantum advantage without a fair classical comparison.

## Edit the guide

1. Place a new link in the most relevant section of `RESOURCES.md`.
2. Keep descriptions factual and short. Disclose access limits.
3. Check internal Markdown links and open the external URL before submitting.
4. In your pull request, state what changed and why it helps learners.

Run the local checks before submitting:

~~~sh
python3 -m unittest discover -s tests
python3 scripts/check_links.py
~~~

The workflow repeats these checks on pull requests and probes external links weekly. A site may block automated requests; verify warnings in a browser before changing an entry. Put each external URL in one primary section and use internal section links for related topics.

For substantial new tracks, propose the learning goal and a small project in an issue first. Maintainers can then decide how to fit it into the guide.

## Conduct

Be respectful and specific in discussions. Critique ideas and evidence, not people. Maintainers may remove spam, harassment, or misleading claims.
