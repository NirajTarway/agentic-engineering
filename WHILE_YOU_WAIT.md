# While you wait: free lessons for topics that AI Odyssey does not have yet

This course links to [AI Odyssey](https://github.com/NirajTarway/ai-odyssey) for the inner workings of models. **Part of AI Odyssey is still being written**: some of those links open a page that says "Coming soon". Every such link is marked "being written" and leads here, to free material by others.

None of it is required for the labs. Read one entry when a lesson mentions something you don't know yet, and stop when you can follow the lesson. For each page we read the headings and the beginning (checked on 2026-12-26), not every line; some need a free account for their exercises.

## How LLMs work

- [How do Transformers work?](https://huggingface.co/learn/llm-course/chapter1/4), Hugging Face LLM Course: from "a model that predicts the next word" to attention.
- [Text generation with LLMs](https://huggingface.co/learn/llm-course/chapter1/8), same course: context length, the two phases of an answer (prefill and decode), and what you wait for.

## Tokenizers

- [Byte-pair encoding](https://huggingface.co/learn/llm-course/chapter6/5) and [WordPiece](https://huggingface.co/learn/llm-course/chapter6/6), Hugging Face LLM Course: each builds the algorithm step by step in Python.

## Sampling

- [How to generate text](https://huggingface.co/blog/how-to-generate), Hugging Face blog: greedy, beam, top-k and top-p, each with the text it produces.

## Limits of LLMs

- [Bias and limitations](https://huggingface.co/learn/llm-course/chapter1/9), Hugging Face LLM Course: a short example of what a model learned from its data.
- [Why Language Models Hallucinate](https://arxiv.org/abs/2509.04664) (paper, 2025): read the summary and the introduction.

## Running a model yourself

- [Ollama quickstart](https://docs.ollama.com/quickstart), section "Run a model locally", or the "Quick start" of [llama.cpp](https://github.com/ggml-org/llama.cpp). In the sister course AI Engineering, the [live labs](https://github.com/NirajTarway/ai-engineering/blob/main/live/README.md) then use that model.

## Hosted APIs

- [Inference Providers](https://huggingface.co/docs/inference-providers/index), Hugging Face: one request format for many models. Any provider's own quickstart does as well: look for how to send messages, set a limit on the answer, and read the token counts.

## Prompting

- [Prompt Engineering Guide: introduction](https://www.promptingguide.ai/introduction), then [techniques](https://www.promptingguide.ai/techniques): from the parts of a prompt to examples in the prompt, step-by-step reasoning and chaining.

## Embeddings

- [Semantic search](https://sbert.net/examples/sentence_transformer/applications/semantic-search/README.html), Sentence Transformers documentation: the idea, a small implementation, and searching then re-ranking.

## RAG

- [Simple RAG for GitHub issues](https://huggingface.co/learn/cookbook/en/rag_zephyr_langchain): load, split, embed, search, answer.
- [Advanced RAG](https://huggingface.co/learn/cookbook/en/advanced_rag): chunk sizes, re-ranking and what to improve first. Both are notebooks of the Hugging Face cookbook; the model part wants a GPU.

## Evaluating LLM applications

- [Your AI product needs evals](https://hamel.dev/blog/posts/evals/), Hamel Husain: one product, three levels of tests, and why to read the traces.
- [Using an LLM as a judge](https://huggingface.co/learn/cookbook/en/llm_judge) and [RAG evaluation](https://huggingface.co/learn/cookbook/en/rag_evaluation), Hugging Face cookbook.

## Fine-tuning

- [Is fine-tuning still valuable?](https://hamel.dev/blog/posts/fine_tuning_valuable.html), Hamel Husain: an opinion with examples; compare it with your own case.
- [Supervised fine-tuning](https://huggingface.co/learn/llm-course/chapter11/3), then [LoRA](https://huggingface.co/learn/llm-course/chapter11/4), then [evaluation](https://huggingface.co/learn/llm-course/chapter11/5), Hugging Face LLM Course: you tune a small model.

## Tools and agent loops

- [What are tools?](https://huggingface.co/learn/agents-course/unit1/tools) and [the thought, action, observation cycle](https://huggingface.co/learn/agents-course/unit1/agent-steps-and-structure), Hugging Face Agents Course.
- [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents), Anthropic: patterns, and when a plain workflow is enough. The page says that parts of its tool overview are out of date; the patterns are what to read.

## MCP

- [What is MCP?](https://modelcontextprotocol.io/docs/getting-started/intro), the official introduction, then the free [MCP Course](https://huggingface.co/learn/mcp-course/unit0/introduction) of Hugging Face.

## Several agents

- [Multi-agent systems](https://huggingface.co/learn/agents-course/unit2/smolagents/multi_agent_systems), Hugging Face Agents Course: one task, first with one agent, then with two.
- [How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system), Anthropic: a team's report on what went wrong and what it cost to run.

## AI safety and guardrails

- [OWASP Top 10 for LLM applications](https://genai.owasp.org/llm-top-10/): ten risks with examples and countermeasures. Start with prompt injection.

## From notebook to project

- [The Good Research Code Handbook](https://goodresearch.dev/): for people who write code for research and never learned to organise it.
- [Cookiecutter Data Science](https://cookiecutter-data-science.drivendata.org/): look at the folder structure and ask what each folder is for.

## Serving a model

- [FastAPI: first steps](https://fastapi.tiangolo.com/tutorial/first-steps/): a small web service, step by step.
- [vLLM quickstart](https://docs.vllm.ai/en/latest/getting_started/quickstart.html): serving an open model behind an API (wants a GPU).

## Docker

- [Docker: get started](https://docs.docker.com/get-started/introduction/), official: what a container is, run one, keep data, run several together.

## Monitoring and drift

- [What is data drift?](https://www.evidentlyai.com/ml-in-production/data-drift), Evidently: kinds of drift and how to detect them.

## Deploying an application

- [Docker Spaces](https://huggingface.co/docs/hub/spaces-sdks-docker), Hugging Face: put a small container online, with its secrets kept out of the code.
- [Made With ML](https://github.com/GokuMohandas/Made-With-ML): a whole project from training to serving, tests and a pipeline.

---

**Maintainers:** when an AI Odyssey lesson is finished, delete its line from `tools/odyssey_in_progress.json` and run `python tools/odyssey_links.py`. It removes the marks. CI fails if a link to an unfinished lesson has no mark.
