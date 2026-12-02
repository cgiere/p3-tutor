# The Attention Mechanism Resources

## Knowledge

- [Paper: "Attention Is All You Need" (Vaswani et al., 2017)](https://arxiv.org/pdf/1706.03762)
  The original definition of scaled dot-product and multi-head attention, with d_k = d_model/h and W^O. Use for: exact definitions and the motivation for multiple heads.
- [Blog: "The Illustrated Transformer" by Jay Alammar](https://jalammar.github.io/illustrated-transformer/)
  Picture-first walk through the matrices and the "it" example (only seen via search summaries and mirrors this session; open it before relying on details). Use for: visual intuition.
- [Textbook: Dive into Deep Learning, 11.5 Multi-Head Attention](https://www.d2l.ai/chapter_attention-mechanisms-and-transformers/multihead-attention.html)
  Open textbook chapter with code for splitting into heads. Use for: implementation and reshaping.
- [Paper: "Are Sixteen Heads Really Better than One?" (Michel, Levy, Neubig, 2019)](https://arxiv.org/abs/1905.10650v2)
  Shows many heads can be pruned at test time with little loss. Use for: caution about head roles and redundancy (M2).

## Wisdom (Communities)

- r/MachineLearning (subreddit) and the Hugging Face forums
  Use for: asking how specific models set head counts and sizes. (Names only; no link was verified this session.)
