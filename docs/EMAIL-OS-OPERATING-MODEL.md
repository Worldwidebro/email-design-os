# Email OS operating model

Status: proposed integration, offline pilot only.

## Layers
Intelligence, strategy, design, content, CTA, automation, orchestration, delivery, inbox, compliance, security, observability, attribution, optimization and governance. Preserve the existing 29 design layers.

## Handoffs
Growth -> Funnel -> clients -> playbooks -> Email OS -> SMTP -> customer action -> clients/Funnel/VEX. Logic evaluates policy; Trigger supplies events; TaskEngine executes approved work; ScheduleOS supplies approved timing. clientportal owns authenticated destinations; WorldwidebroCallCenter supplies permitted follow-ups. connections, maps, IDCrosslink and SSOT reconcile identities and contracts. No integration is claimed verified.

## Contract
Every intent requires venture, client, event, template version, sender, permission, suppression state, approved HTTPS CTA and idempotency key. Unknown policy fails closed. Never put customer payloads in Git. Inbound replies go to human review. Provider receipts must correlate by message ID and replay must produce one logical outcome. VEX tracks delivery, bounce, reply, click, booking and collected revenue separately; clicks are not revenue.

## Roadmap
P0: verify owners, brand assets, destinations, consent and synthetic lead-to-booking per pilot venture. P1: persistent outbox, tenant isolation, provider adapters, signed webhooks, retry limits, suppression, inbox and call/SMS handoffs. P2: VEX attribution, approved experiments and feedback. No live sending, payment or scheduling without approval.
