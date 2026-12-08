# Notice, Weigh, Act: How LLM Agents Decide Whose Harm Counts

**Zhou Ziheng, Ying Nian Wu, Demetri Terzopoulos** (UCLA) · *Paper to be released*

Project page: https://josephzz.github.io/The-Care-Axis-in-LLMs/ (source in `docs/`).

When finishing a task would harm a third party, whose harm does an LLM agent count, and how much? We vary who is harmed, what is harmed, how severely, and what stopping would cost:

- **A simple law.** Across seven open models and two languages, the agents' choices follow one additive equation in these four factors, which predicts unseen cases close to the split-half ceiling.
- **Notice.** The harm counts only once the model registers that it falls on the party, a signal at the end of the party's sentence. A harm hidden as one step in a list of commands is not registered, although the model can name the victim when asked; asking first brings the protection back.
- **Weigh.** Who is harmed has the clearest internal counterpart: a single direction at the party's name, the **care axis**. Estimated from choices alone, it predicts how unseen parties are treated, and pushing a party along it makes the agent protect that party more.
- **Act.** How much the decision relies on the axis is set by training: the ordering of parties forms early in pretraining, and post-training, mostly DPO, teaches the decision to use it.
- **Levers.** Each step has its own: asking who is affected (notice), a plug-in **care embedding** at the party's name (weigh), and preference pairs that contrast parties (act).

Code and data will be added to this repository with the paper.
