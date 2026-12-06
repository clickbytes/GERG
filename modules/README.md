# modules

Submodules of the author's other repositories, each pinned to a commit. **Empty on purpose:** a repository enters here only in the commit that first imports its code, with an integration test (D-0003). Until then it is referred to by URL and commit in [docs/UPSTREAM.md](../docs/UPSTREAM.md).

When one enters:

```sh
git submodule add https://github.com/clickbytes/NAME.git modules/NAME
git -C modules/NAME checkout <commit tested>
```

and the same commit records the integration test and a line in docs/UPSTREAM.md.
