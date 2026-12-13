# System design questions

References to point to and draw from:
- donnemartin/system-design-primer, https://github.com/donnemartin/system-design-primer - the classic
  study guide: scalability, CAP, caching, load balancers, databases, async, worked interview problems
  (URL shortener, Twitter timeline, web crawler...).
- karanpratapsingh/system-design, https://github.com/karanpratapsingh/system-design - a course-style
  walkthrough from networking basics to case studies (WhatsApp, Netflix, Uber...).

How to answer:
1. Clarify scale and requirements (users, QPS, read/write ratio, latency, consistency needs).
2. Back-of-envelope numbers before boxes.
3. High-level design, then the one or two components that are hard for this problem.
4. Trade-offs and what would change at 10x.
5. Name the section of one of the two references that covers the topic, so the user can go deeper.
