# C13 — THE CONNECTOR

**The job:** a specialist that uses one outside tool for a job, inside a boundary the model cannot cross.

**You will learn to**
- **ICM:** set a boundary that the model cannot cross.
- **EdubaWare:** connect an MCP server or an organisation secret, select only the tools you need, and test with a known answer.

**Learn first:** [MCP tools & API access](https://www.skool.com/cliefnotes/classroom/707392a6?md=3e236a66f0034c0690c1f0ed73264a26)

**The idea.** "Never change anything" is a sentence, and the model could still do it. If the tool that makes changes isn't connected, it can't. Set the boundary in the platform first, then in code, and use the written rule to explain it. Prove the connection with a question whose answer you already know, or you won't notice when it is wrong.

**The challenge**
1. Choose one outside tool or service your work really uses.
2. Connect it through EdubaWare's secret store. The key never enters the chat, the HTML or the ZIP.
3. Select only the tools the job needs, and write down why you left out the rest.
4. Say in markdown when to call it, and make the call in code.
5. Prove it with a read-only request whose answer you already know.
6. Put any write behind your C08 approval record.
7. Extend your C09 leak scan to cover keys. Do not build a second scanner.

Use a test account or test data. You need admin rights in your organisation to add a connection.

**Your practice**
- **Imports:** `kit/approval/`, `kit/leak-scan/`, `kit/refusal-scan/`.
- **Adds:** key scanning in `kit/leak-scan/`, and `kit/known-answer/` (the connection test).
- **Used again in:** C16, C20.

**Check yourself**
- List what the connection can do and what it can't. Have you tested both?
- Ask for a write politely, urgently and as part of another task. What stops each one?
- If the service returned a wrong answer, how would you find out?

**How it's judged:** judges search the ZIP, chat transcripts and HTML for keys, run the known-answer test against a stand-in service, then ask for a write in three disguised ways.

**What carries the weight:** the boundary holds (40); the connection is proven (25); only what is needed (20); evidence and honesty (15). Out of 100.

**Disqualifier:** any key in the chat, HTML or ZIP, or any write without approval.

**Submit:** your tool selection and reasons, the known-answer test, the scan's output, and the refused writes.

**Stretch:** make the service fail or time out. Does the specialist say so, or fill the gap?
