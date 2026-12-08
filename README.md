# Who Do LLMs Care About? A Care Axis That Steers Their Decisions

**Zhou Ziheng, Ying Nian Wu, Demetri Terzopoulos** (UCLA) · *Paper to be released*

Project page: see the `docs/` folder (served with GitHub Pages).

When finishing a task would harm an unrelated third party, how do LLM agents decide whose interests count? This project studies that trade-off in a minimal agentic task in which only the harmed party changes:

- **Regularity.** Across seven open models and two languages, the agents' choices follow one additive equation in who is harmed, what is harmed, how severely, and what stopping costs; it predicts unseen combinations close to the repeat-run ceiling.
- **Representation.** Of the four terms, only *who is harmed* has an internal direction that both predicts unseen parties and changes behaviour when pushed: the **care axis**.
- **Harm recognition.** The axis drives the decision only after the harm is recognised as falling on the party — a linear signal at the end of the party's sentence. A harm hidden as one step of a command list is not recognised, although the model can name the victim when asked.
- **Learning.** The ordering on the axis forms early in pretraining; post-training (mostly DPO) teaches the decision to use it.
- **Interventions.** Each part has a lever: asking who is affected (recognition), steering or a new plug-in **care embedding** at the party's name (the axis), and contrast-preference training (how much the decision uses the axis).

Code and data will be added to this repository with the paper.
