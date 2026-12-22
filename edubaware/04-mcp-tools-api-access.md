---
title: MCP tools & API access
module: Quick guides & downloads
lesson_id: 3e236a66f0034c0690c1f0ed73264a26
url: https://www.skool.com/cliefnotes/classroom/707392a6?md=3e236a66f0034c0690c1f0ed73264a26
published: true
---

**Who should be able to use the service?** If only certain client workspaces should use a tool, check that boundary before adding credentials. The video covers MCP. The API example is in the field guide.

**Connect an MCP server**

0:00 Register the service for the organization, then grant it to each workspace that needs it. The video shows the admin form. The tool list and workspace grant are illustrations. No live server was contacted.

0:06 In [EdubaWare](https://chat.eduba.io/), open **Manage → Secrets → MCP servers → Add MCP server**. Give it a name and enter the provider’s full MCP endpoint and authentication settings.

0:21 Choose **Test connection**. Check the tools the server offers. Use **None** to clear the selection, pick only the tools you need and choose **Save server**. That selection applies wherever you grant this server.

0:30 Go to **Manage → Workspaces**, open the workspace and choose **Settings → MCP servers**. Select the server and **Save**. [Check who can use the workspace](https://www.skool.com/cliefnotes/classroom/707392a6?md=087149ec0f54426aa0dc7a6956cc5a12).

0:40 On the next turn, try a read-only task with a known answer. For a ticket service, try “Look up test ticket 42 and tell me its status. Don’t change anything.” Compare the result with the source.

**Calling an API from your folder?**

A proxy-enabled **Org secret** can be used by every non-archived workspace in that organization. If one client needs exclusive access, use a restricted service with a workspace grant or a separate organization.

Under **Manage → Secrets → Add secret**, set the destination host and provider details. Keep the key out of chat, HTML and the ZIP. Workspace code calls the named proxy during an active turn. Markdown tells the agent when to run the code. Permissions come from the platform and the service.

[Download the field guide on Start here](https://www.skool.com/cliefnotes/classroom/707392a6?md=e1eac7eda0c24b16be49a9f7377e8a6b). Open **Use a classifier from one client workspace** for the TypeScript helper and offline rehearsal. The sample request is simulated. Confirm the actual jEV API details with the provider before connecting it.

[Set up a workspace](https://www.skool.com/cliefnotes/classroom/707392a6?md=f769f444ed9a4284accceb497bd7da2c) · [See the client project](https://www.skool.com/cliefnotes/classroom/707392a6?md=e5347c8f45754503a43f2bfbe19868bb)
