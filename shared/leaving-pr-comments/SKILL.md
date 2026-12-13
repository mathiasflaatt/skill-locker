---
name: leaving-pr-comments
description: Use whenever leaving comments on GitHub.
---

Prefix every GitHub comment (including inline reviews, bot/reviewer replies and resolution/dismissal explanations):

```md
> [!NOTE]
> 🤖 **<model> responding on behalf of <user>**

Actual comment starts here.
```

Use verified public model (otherwise harness) and user's name/login. Exclude PR descriptions, commits and explicitly unattributed verbatim requests.

Lead with conclusion; cite code, behavior, checks or reproduction. Separate facts from judgment. Skip filler, thanks and status.

Before posting, screen everything (quotes/attachments included) for secrets/private details. Preview exact spacing and quoting; omit rules, Setext, headings, footers and duplicate attribution. Verify GitHub returned a comment/review URL. Resolve threads only after successful replies.
