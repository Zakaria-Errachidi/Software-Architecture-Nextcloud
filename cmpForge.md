# Features comparisons

|                         | Gerrit       | Gogs                                                         | Gitea   | Forgejo | Redmine | Sourcehut                               | Trac                                                                 | Tuleap                                  |
| :---------------------  | :----:       | :--:                                                         | :---:   | :-----: | :-----: | :-------:                               | :--:                                                                 | :----:                                  
| Bug Tracking / Issues   | [X](https://issues.gerritcodereview.com/issues?q=is:open) | [X](https://gogs.io/img/screenshots/2.png) | [X](https://docs.gitea.com/?_gl=1*h51chd*_gcl_au*Mzc0NDYwNzU2LjE3Mjg0MDA4MzM) | [X](https://forgejo.org/docs/latest/user/issue-tracking-basics/) | X  | [X](https://man.sr.ht/todo.sr.ht/) | [X](https://trac.edgewall.org/about) | [X](https://www.tuleap.org/product/features/issue-tracking)  |
| Code review             | [X](https://www.gerritcodereview.com/)            |      | [X](https://docs.gitea.com/?_gl=1*h51chd*_gcl_au*Mzc0NDYwNzU2LjE3Mjg0MDA4MzM)       | [X](https://forgejo.org/docs/latest/user/pull-requests-and-git-flow/#reviews) | X       | [X](https://man.sr.ht/git.sr.ht/send-email.md) | [X](https://trac.edgewall.org/wiki/CodeReview)   | [X](https://blog.tuleap.org/tuleap-pull-request-open-source-code-review-tool)                                       |
| Continuous Integration  | [X](https://gerrit-review.googlesource.com/q/status:open+-is:wip)            |            |   [X](https://about.gitea.com/products/runner/)  | [X](https://forgejo.org/docs/v1.20/user/actions/) | X       | [X](https://man.sr.ht/builds.sr.ht/)    | [X](https://trac.edgewall.org/wiki/PluginList#ContinuousIntegration) | [X](https://www.tuleap.org/product/features/continuous-development)     |
| Mirroring               |              |         |    [X](https://docs.gitea.com/usage/repo-mirror)     | [X](https://forgejo.org/docs/latest/user/repo-mirror/) |   [X](https://www.redmine.org/plugins/redmine_git_mirror)      |            |                                                                      |                                         |
| Git LFS                 | [X](https://gerrit.googlesource.com/plugins/lfs/+/master/src/main/resources/Documentation/config.md)  | [X](https://github.com/gogs/gogs/blob/main/docs/user/lfs.md) | [X](https://docs.gitea.com/administration/git-lfs-setup)   | [X](https://forgejo.org/docs/latest/admin/config-cheat-sheet/#lfs-lfs) |         |        |           | [X](https://docs.tuleap.org/user-guide/code-versioning/git.html#git-large-file-storage-lfs)      |
| Internal messaging      |              |           |         |         |         | [X](https://man.sr.ht/chat.sr.ht/)   | X   |         |
| Signed pushes           | [X](https://gerrit-review.googlesource.com/Documentation/user-signedoffby.html) |           | [X](https://docs.gitea.com/administration/signing)    | [X](https://forgejo.org/docs/latest/admin/signing/) |         |                 |                                                                      | ?                                       |
| Project Management      |              | ?         | [X](https://blog.gitea.com/introducing-new-features-of-labels-and-projects/)       | [X](https://forgejo.org/) | X       |        | [X](https://trac.edgewall.org/about)  | [X](https://www.tuleap.org/fr/solutions/par-role/chefs-projets)   |
| Self Hosted Development | [X](https://gerrit.googlesource.com/gerrit)      |         |   [X](https://about.gitea.com/products/gitea/)   | [X](https://codeberg.org/forgejo/forgejo/) | [X](https://www.redmine.org/projects/redmine) | [X](https://sr.ht/~sircmpwn/sourcehut/) | [X](https://trac.edgewall.org/browser)      | [X](https://tuleap.net/projects/tuleap) |
| Main language           | Python, Java | JS, Go                                                       | [Go, Gin](https://docs.gitea.com/) | Go      | Ruby    | Go, Python                              | Python                                                               | PHP                                     |
| Latest release | 3.10.2 (10/24) | 0.13.0 (02/23)| [1.22.3 (10/24)](https://github.com/go-gitea/gitea/releases)| 9.0.1 (10/24)| 5.1.4 (11/24)| 0.84.1 (09/24)| 1.6 (09/23)| 16.0 (10/24)|
| Latest commit date | 11/24 | 11/24 | [11/24](https://github.com/go-gitea/gitea/commits/main/) | [11/24](https://codeberg.org/forgejo/forgejo/activity/recent-commits) | 12/23 | 09/24  | 11/24 | 12/23 |
| # Of contributors in 2023 | [101](https://gerrit-review.googlesource.com/q/owner) | 1 | [1404](https://github.com/go-gitea/gitea/graphs/contributors) | [121](https://codeberg.org/forgejo/forgejo/activity/yearly) | 4 | 43 | [8](https://github.com/redmine/redmine) | 18 |

Table: Available notable functionalities for each forge.

*Those numbers were retrieved on November 2024*

\newpage

|                        | Gerrit | Gogs                                                          | Gitea | Forgejo | Redmine | Sourcehut                                                                             | Trac                                                                  | Tuleap |
| :--------------------- | :----: | :--:                                                          | :---: | :-----: | :-----: | :-------:                                                                             | :--:                                                                  | :----: |
| Windows                |        | [X](https://gogs.io/docs/installation/run_as_windows_service) | X     | X       | [X](https://www.redmine.org/projects/redmine/wiki/RedmineInstall)       |                                                                                       | [X](https://trac.edgewall.org/wiki/1.2/TracUpgrade#UpdatetheTracCode) |        |
| MacOS                  | X      | [X](https://gogs.io/docs/installation)                        | X     | X       | [X](https://www.redmine.org/projects/redmine/wiki/RedmineInstall)       |                                                                                       | [X](https://trac.edgewall.org/wiki/1.2/TracUpgrade#UpdatetheTracCode) |        |
| Linux                  | X      | [X](https://gogs.io/docs/installation)                        | X     | [X](https://v9.next.forgejo.org)       | [X](https://www.redmine.org/projects/redmine/wiki/RedmineInstall)       | [X](https://git.sr.ht/~sircmpwn/sr.ht-docs/tree/master/builds.sr.ht/compatibility.md) | [X](https://trac.edgewall.org/wiki/1.2/TracUpgrade#UpdatetheTracCode) | [X](https://docs.tuleap.org/installation-guide/step-by-step/introduction.html)      |

Table: Availability of the software (server) on different operating systems

|                         | Saas                                     | On Premise                               |
| :---------------------  | :--------------------------------------- | :--------------------------------------- |
| Github                  | 0/$4(Team)/$21(Enterprise)               | NA                                       |
| Gitlab                  | 0/$29(Premium)/contact(Ultimate)         | 0/$29(Premium)/contact(Ultimate)         |
| Bitbucket               | 0/$3(standard)/$6(Premium)               | NA                                       |
| Gitea                   | $9.5(small companies)/$19                |                                          |
| Sourcehut               | $2/5/10                                  |                                          |
| Tuleap                  | €13/25                                   | €23                                      |


Table: Price comparison for commercial support. Note that forges not listed in this list have no public commercial support.

*Those prices apply per user per month. "Contact" means "contact sales", i.e. no public price is given.*

\newpage

|           | Gerrit | Gogs  | Gitea | Forgejo | GitLab | Redmine | Sourcehut | Trac  | Tuleap |
| :-------- | :----: | :---: | :---: | :-----: | :----: | :-----: | :-------: | :---: | :----: |
| BitBucket |        |       |   X   |    X    |    X   |    X    |           |       |        |
| Gerrit    |   X    |       |       |         |        |    X    |           |       |        |
| Gogs      |        |   X   |   X   |    X    |        |         |           |       |        |
| Gitea     |        |       |   X   |    X    |    X   |         |           |       |        |
| Forgejo   |        |       |   ?   |    X    |    ?   |         |           |       |        |
| GitLab    |        |       |   X   |    X    |    X   |         |           |       |        |
| GitHub    |        |       |   X   |    X    |    X   |    X    |           |       |        |
| Redmine   |        |       |       |         |        |    X    |           |       |        |
| Sourcehut |        |       |       |         |        |         |     X     |       |        |
| Trac      |        |       |       |         |        |         |           |   X   |        |
| Tuleap    |        |       |       |         |        |         |           |       |    X   |

Table: Interoperability among self hosted forges. A forge in a column can import projects from a forge in a row if marked with an X.

|              | Gerrit | Gogs  | Gitea | Forgejo | GitLab | Redmine | Sourcehut | Trac  | Tuleap |
| :----------- | :----: | :---: | :---: | :-----: | :----: | :-----: | :-------: | :---: | :----: |
| Integrated   |        |       |       |   [X](https://forgejo.org/docs/v1.20/user/actions/)      |        |         |           |       |        |
| Jenkins      |        |       |       |         |        |         |           |       |        |
| Drone-CI     |        |       |       |         |        |         |           |       |        |
| Woodpecker-CI|        |       |       |    [?](https://woodpecker-ci.org/docs/administration/forges/forgejo)    |        |         |           |       |        |

Table: Availability of continuous integration. Integration with standalone CI systems.
