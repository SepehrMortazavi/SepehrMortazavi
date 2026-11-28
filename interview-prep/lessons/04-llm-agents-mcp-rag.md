# درس ۴: (LLM)، فراخوانی ابزار، عامل، (MCP) و (RAG)

خلاصه‌ی درس. کد و خروجی‌های واقعی در `examples/agent/` است.

## (LLM)
- مدل زبانی بزرگ، توکن بعدی را پیش‌بینی می‌کند. اصطلاح‌ها: توکن (Token)، پنجره‌ی زمینه (Context Window)، تاریخ قطع دانش (Training Cutoff)، توهم (Hallucination).
- به داده‌ی خصوصی دسترسی ندارد، مگر از راه زمینه (Retrieval) یا ابزار.

## فراخوانی ابزار (Tool Calling)
- ابزار با نام، توضیح و (JSON Schema) به مدل معرفی می‌شود.
- مدل فقط درخواست ساختاریافته (`tool_use`) تولید می‌کند. برنامه ابزار را اجرا می‌کند و نتیجه را با `tool_result` برمی‌گرداند.

## عامل (Agent)
- مدل + ابزار + حلقه + حافظه/وضعیت + نگهبان‌ها (Guardrails).
- (Workflow) یعنی مسیر از پیش تعریف‌شده در کد؛ (Agent) یعنی مدل خودش قدم‌ها را انتخاب می‌کند.
- امنیت: تزریق دستور (Prompt Injection)، کمترین دسترسی (Least Privilege)، تأیید انسانی (Human-in-the-Loop)، ثبت وقایع. مجوز باید در کد ابزار اجرا شود، نه در متن دستور.

## (MCP)
- پروتکل باز روی (JSON-RPC 2.0). نقش‌ها: (Host)، (Client)، (Server). امکانات سرور: (Tools)، (Resources)، (Prompts).
- پیام‌های واقعی: `examples/agent/mcp_raw_output.txt`.
- اجرای واقعی عامل روی فضای داده: `examples/agent/agent_run_transcript.txt`.

## (RAG)
- قطعه‌بندی (Chunking)، بردارسازی (Embedding)، نمایه (Index)، بازیابی (Retrieval)، ساخت دستور با منبع، تولید پاسخ.
- فیلتر مجوز باید قبل از ورود قطعه‌ها به زمینه‌ی مدل اعمال شود.
- اجرا: `examples/agent/rag_demo.py` و `rag_output.txt`.

## منابع
- [Anthropic: Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- [Model Context Protocol: Architecture](https://modelcontextprotocol.io/specification/latest/architecture)
- [Lewis et al. 2020: Retrieval-Augmented Generation](https://arxiv.org/abs/2005.11401)
- [Claude tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)
