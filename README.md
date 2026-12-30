<!-- Don't delete it -->
<div name="readme-top"></div>

<!-- Organization Logo -->
<div align="center" style="display: flex; align-items: center; justify-content: center; gap: 16px;">
  <img alt="AOSSIE" src="public/aossie-logo.svg" width="175">
  <img alt="AOSSIE Skills" src="public/skills-logo.svg" width="175" />
</div>

&nbsp;

<!-- Organization/Project Badges -->
<div align="center">

[![Static Badge](https://img.shields.io/badge/aossie.org/Skills-228B22?style=for-the-badge&labelColor=FFC517)](https://aossie.org/)
[![Best Practices](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/AOSSIE-Org/Skills/main/checklist-status.json)](./BestPracticesChecklist.md)

</div>

<!-- Organization/Project Social Handles -->
<p align="center">
<!-- X (formerly Twitter) -->
<a href="https://x.com/aossie_org">
<img src="https://img.shields.io/twitter/follow/aossie_org" alt="X (formerly Twitter) Badge"/></a>
&nbsp;&nbsp;
<!-- Discord -->
<a href="https://discord.gg/hjUhu33uAn">
<img src="https://img.shields.io/discord/1022871757289422898?style=flat&logo=discord&logoColor=white&logoSize=auto&label=Discord&labelColor=5865F2&color=57F287" alt="Discord Badge"/></a>
&nbsp;&nbsp;
<!-- LinkedIn -->
<a href="https://www.linkedin.com/company/aossie/">
  <img src="https://img.shields.io/badge/LinkedIn-black?style=flat&logo=LinkedIn&logoColor=white&logoSize=auto&color=0A66C2" alt="LinkedIn Badge"></a>
&nbsp;&nbsp;
<!-- Youtube -->
<a href="https://www.youtube.com/@AOSSIE-Org">
  <img src="https://img.shields.io/youtube/channel/subscribers/UCKVVLbawY7Gej_3o2WKsoiA?style=flat&logo=youtube&logoColor=white%20&logoSize=auto&labelColor=FF0000&color=FF0000" alt="Youtube Badge"></a>
</p>

---

<div align="center">
<h1>AOSSIE Skills</h1>
<h3>Organization-wide skills for AI coding agents</h3>
</div>

This repository holds the **general, organization-wide skills** shared by every AOSSIE project. Each skill is a `SKILL.md` file that tells an AI coding agent (Claude Code, Cursor, Copilot, etc.) how to behave when working on an AOSSIE repository: how to onboard a contributor, which AI-usage and disclosure rules to follow, which architecture standards apply, and how to use MCP servers.

Skills here are deliberately **project-agnostic**. Anything specific to a single repository (its architecture, boundaries, setup) belongs in that repository's own `AGENTS.md` and `.agent/` folder, not here.

---

## 📚 Skills

> [!IMPORTANT]
> **The org-wide skills have moved to [AOSSIE-Org/.skills](https://github.com/AOSSIE-Org/.skills)**, a Claude Code
> plugin marketplace with `contributor`, `maintainer` and `admin` plugins. The skills that used to live here
> (`contributor-onboarding`, `GIT-DIS-AIPolicy`, `project-template`, `mcp-integration`) were cleaned up and merged
> into `aossie-contributing` and `aossie-architecture` there.
>
> ```
> /plugin marketplace add AOSSIE-Org/.skills
> /plugin install contributor@aossie
> ```

This repository now hosts the **Skills ecosystem** project: the tools that use those skills (Skill Bot,
PR Dashboard), the [interactive simulation](./InteractiveSimulation/) and the shared [GLOSSARY.md](./GLOSSARY.md).
Propose changes to the skills themselves in [AOSSIE-Org/.skills](https://github.com/AOSSIE-Org/.skills).

---

## 🔗 Used By

* **[Skill Bot](https://github.com/AOSSIE-Org/SkillBot)** (Discord Assistant): Answers contributor queries using local and org-wide skill files and logs knowledge gaps. Syncs the skills in this repository into its `org-wide-skills/` folder.
* **[PR Dashboard](https://github.com/AOSSIE-Org/PullRequestDashboard)** (Conflict DAG): Fetches open PRs, extracts summaries, clusters overlapping files, and runs local model inference to render a dependency DAG highlighting merge sequences and conflicts.

---

## 🙌 Contributing

⭐ Don't forget to star this repository if you find it useful! ⭐

Skill definitions are maintained in [AOSSIE-Org/.skills](https://github.com/AOSSIE-Org/.skills): propose skill changes there. Contributions to the ecosystem tools, the simulation and the glossary are welcome here.

See [AGENTS.md](./AGENTS.md) and the [Contribution Guidelines](https://github.com/AOSSIE-Org/.github/blob/main/CONTRIBUTING.md) for details. All project communication happens on [Discord](https://discord.gg/hjUhu33uAn).

---

## ✅ Validate skill metadata

Install the validation dependency and run the same check used by CI:

```bash
python -m pip install -r requirements-validation.txt
python scripts/validate_skills.py
```

To run the validator's unit tests locally:

```bash
python -m unittest discover -s tests -t . -v
```

## ✨ Maintainers

* [Karun Pacholi](https://github.com/kpj2006) - Lead Developer & Architect
* [zahnentferner](https://github.com/Zahnentferner) - admin & reviewer

---

## 📍 License

This project is licensed under the GNU General Public License v3.0.
See the [LICENSE](LICENSE) file for details.

---

## 💪 Thanks To All Contributors

Thanks a lot for spending your time helping this project grow. Keep rocking 🥂

[![Contributors](https://contrib.rocks/image?repo=AOSSIE-Org/Skills)](https://github.com/AOSSIE-Org/Skills/graphs/contributors)

© 2026 AOSSIE
