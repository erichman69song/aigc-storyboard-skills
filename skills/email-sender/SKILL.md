---
name: email-sender
description: Send automated emails using a Python script via SMTP. Use when needing to send notification emails, reports, or business communications automatically.
---

# Email Sender

## Overview

This skill allows the agent to automatically send emails via an SMTP server using a Python script. It's particularly useful for sending daily reports, triggering notifications for client inquiries (e.g., from the BANT agent), or delivering processed assets to clients.

## Configuration

Before using this skill, the following environment variables must be configured in your system or passed directly to the `exec` tool:

- `SMTP_SERVER`: The SMTP server address (default: smtp.qq.com)
- `SMTP_PORT`: The SMTP port (default: 465 for SSL)
- `SMTP_USER`: The authentication user (typically your email address)
- `SMTP_PASS`: The authentication password (or app-specific password)
- `SMTP_SENDER`: The "From" address (defaults to SMTP_USER)

You can store these in `TOOLS.md` or a local `.env` file for the agent to read, or directly request the user to provide them when setting up a cron job or an automated workflow.

## Usage Guide

Use the `exec` tool to run the bundled script:

```bash
# Example text email
SMTP_USER="your@email.com" SMTP_PASS="your_password" python3 scripts/send_email.py \
  --to "client@example.com" \
  --subject "Your AIGC Video Quote" \
  --body "Hello, here is the quote for your requested video..."

# Example HTML email
SMTP_USER="your@email.com" SMTP_PASS="your_password" python3 scripts/send_email.py \
  --to "client@example.com" \
  --subject "Weekly Report" \
  --body "<h1>Weekly Report</h1><p>All green.</p>" \
  --html
```

## Workflows

1. **Daily Report Generation**: Use an agent to read daily sales/leads, generate a summary Markdown, convert to HTML, and send it to the CEO using this skill.
2. **Client Auto-responder**: Once the "Biz-Gatekeeper" agent qualifies a lead, it can trigger this skill to send an official pricing sheet or scheduling link to the client's email.
