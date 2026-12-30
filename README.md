# Worldwidebro Email OS

Enterprise email lifecycle operating system. Repository slug retained for compatibility. Existing design foundation is preserved below; integration claims require runtime verification.

Email OS owns template selection, rendering, CTA validation, communication policy, delivery intent and outcome correlation. Funnel owns stage; clients owns identity and consent; playbooks owns procedures; SMTP owns transport; TaskEngine and ScheduleOS own execution and timing. Live sending is disabled by default.

See [operating architecture](docs/EMAIL-OS-OPERATING-MODEL.md), [pilot registry](registries/email-os-pilot.json), and [offline policy engine](email_os/policy.py).

## Existing design foundation

Complete operating system for email marketing, design, and automation across 712 ventures.

**Status:** MVP Phase 1 (Design system foundation)  
**Owner:** Worldwidebro Holdings  
**Integration:** IZA OS + Supabase + n8n + Resend + Stripe

## What It Is

A unified email operating system covering:
- 29-layer email design information architecture
- Reusable component library (15 core components)
- Multi-venture design system (brand tokens, templates, typography)
- Campaign management (audience, personalization, A/B testing)
- Compliance automation (CAN-SPAM, GDPR, CASL, CCPA)
- Analytics & attribution (open rates, click tracking, revenue)
- AI-assisted generation (subject lines, copy, recommendations)

## Quick Start

```bash
# Clone locally
git clone https://github.com/worldwidebro/email-design-os.git
cd email-design-os

# View design system
cat docs/DESIGN_SYSTEM.md

# Use templates
cp templates/welcome.html templates/my-campaign.html

# Deploy via n8n or Resend
# Live sending requires separate authorization and verified provider configuration.
```

## Architecture

```
email-design-os/
├── 01-campaign-info/
├── 02-brand-identity/
├── 03-audience/
├── 04-personalization/
├── 05-content/
├── 06-layout/
├── 07-components/
├── 08-typography/
├── 09-colors/
├── 10-images/
├── 11-video-gif/
├── 12-buttons-ctas/
├── 13-product-blocks/
├── 14-social-proof/
├── 15-footer/
├── 16-compliance/
├── 17-tracking/
├── 18-deliverability/
├── 19-accessibility/
├── 20-mobile-optimization/
├── 21-dynamic-content/
├── 22-ab-testing/
├── 23-analytics/
├── 24-templates/
├── 25-design-tokens/
├── 26-ai/
├── 27-integrations/
├── 28-assets/
├── 29-settings/
├── docs/
├── scripts/
└── .env.example
```

## Supported Integrations

- **ESPs:** Resend (primary), Mailchimp, Klaviyo, Customer.io
- **CRM:** Supabase (ventures, contacts, leads)
- **Analytics:** Supabase event tracking
- **Commerce:** Stripe, WooCommerce
- **Automation:** n8n workflows, Zapier
- **Observability:** Langfuse

## Key Features

✅ Multi-venture support  
✅ 24 pre-built templates  
✅ Component library (15 reusable blocks)  
✅ Design tokens  
✅ Personalization  
✅ Dynamic content  
✅ A/B testing  
✅ Compliance automation  
✅ Accessibility  
✅ Mobile optimization  
✅ Analytics  
✅ AI assistance

## Wired into IZA OS

Integrates with:
- Supabase tables: ventures, venture_leads, venture_campaigns, venture_emails
- Neo4j: venture→template relationships
- Qdrant: email template semantic search
- n8n: automated workflows
- Langfuse: cost & performance tracking

---

Owner: Worldwidebro Holdings

## [[Repository Service Registry]]

This repository is a proposed provider in the Worldwidebro ecosystem. Confirm the service against the implementation and accountable owner before operational routing.

| Attribute | Proposed assignment |
| --- | --- |
| Service domain | Sales |
| Primary consumer | [[worldwidebroGrowth]] ([repository](https://github.com/Worldwidebro/worldwidebroGrowth)) |
| Responsibility | Reusable email design and rendering |
| Candidate reference | repo-service-051 |
| Verification | Proposed; verify against README/code |

### [[Service Contract]]

- **Inputs:** Authorized leads, customer requests, campaign or service context.
- **Outputs:** Qualified handoffs, customer outcomes and performance records.
- **Ownership:** Resolve the repository and consumer IDs with [[IDCrosslink]], and confirm venture ownership in [[VentureRegistry]].
- **Handoff:** Register the provider-to-consumer relationship in [[connections]] with an interface, authorization and evidence; publish verified topology through [[maps]].
- **Evidence:** Record source, revision, operating status and validated results in [[companybrain]]. Use [[SSOT]] for canonical authority and [[IzaOs]] for approved execution.

[Repository service candidates](https://github.com/Worldwidebro/SSOT/blob/main/registries/repository-service-candidates.json) · [Identity](https://github.com/Worldwidebro/IDCrosslink) · [Connections](https://github.com/Worldwidebro/connections) · [Maps](https://github.com/Worldwidebro/maps) · [CompanyBrain](https://github.com/Worldwidebro/companybrain)

## Portfolio handoffs

The proposed customer support bot is archived. Route replies to human review until a replacement is verified. Use an approved template version and sender identity. Suppress opted-out recipients and correlate delivery events by message ID.

| Route | What changes hands | Status |
| --- | --- | --- |
| Receive from Campaign team | campaign brief and audience permissions reference | Proposed |
| Send to Customer support | approved reply template version | Hold |
| Receive from Contact center | permitted follow-up request with template ID | Proposed |
| Send to Portfolio reporting | delivery or bounce receipt for campaign owner | Proposed |

**Verification gap.** Each row describes a separate candidate exchange. Before enabling it, confirm the owner and interface, then trace a synthetic work ID through both sides. Require one matching receipt on replay. If the receipt is missing, mark the task blocked and return it to the sender for review. Keep private payloads out of Git.
