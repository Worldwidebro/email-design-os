# Email Design OS — Supabase Schema

Core tables for email campaigns, templates, and tracking across 712 ventures.

## Tables

### venture_campaigns
Email campaigns per venture.

```sql
CREATE TABLE venture_campaigns (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  venture_id UUID REFERENCES ventures(id),
  
  name TEXT NOT NULL,
  type TEXT, -- welcome, newsletter, promotional, abandoned-cart, etc.
  status TEXT, -- draft, scheduled, sent, paused, archived
  goal TEXT,
  
  audience_segment TEXT,
  recipient_count INT,
  
  template_id TEXT,
  subject_line TEXT,
  preheader TEXT,
  
  ab_test_variant TEXT,
  
  tracking_enabled BOOLEAN DEFAULT true,
  personalization_variables JSONB,
  dynamic_content_rules JSONB,
  
  delivered_count INT DEFAULT 0,
  open_count INT DEFAULT 0,
  click_count INT DEFAULT 0,
  bounce_count INT DEFAULT 0,
  conversion_count INT DEFAULT 0,
  revenue DECIMAL(10, 2) DEFAULT 0.00,
  
  scheduled_at TIMESTAMP WITH TIME ZONE,
  sent_at TIMESTAMP WITH TIME ZONE,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
  updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

CREATE INDEX idx_campaigns_venture_id ON venture_campaigns(venture_id);
```

### venture_emails
Individual email sends (one per recipient).

```sql
CREATE TABLE venture_emails (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  campaign_id UUID REFERENCES venture_campaigns(id),
  venture_id UUID REFERENCES ventures(id),
  
  recipient_email TEXT NOT NULL,
  recipient_name TEXT,
  personalization_data JSONB,
  
  status TEXT, -- queued, sent, delivered, bounced, spam
  message_id TEXT,
  tracking_id TEXT,
  
  sent_at TIMESTAMP WITH TIME ZONE,
  delivered_at TIMESTAMP WITH TIME ZONE,
  opened_at TIMESTAMP WITH TIME ZONE,
  clicked_at TIMESTAMP WITH TIME ZONE,
  clicked_url TEXT,
  
  converted_at TIMESTAMP WITH TIME ZONE,
  conversion_value DECIMAL(10, 2),
  
  created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

CREATE INDEX idx_emails_campaign_id ON venture_emails(campaign_id);
CREATE INDEX idx_emails_recipient_email ON venture_emails(recipient_email);
```

### email_templates
Reusable templates (24 pre-built + custom).

```sql
CREATE TABLE email_templates (
  id TEXT PRIMARY KEY,
  name TEXT NOT NULL,
  category TEXT,
  
  subject_line_template TEXT,
  preheader_template TEXT,
  html_content TEXT,
  
  design_tokens_id TEXT,
  components JSONB,
  available_variables TEXT[],
  
  average_open_rate DECIMAL(3, 2),
  average_click_rate DECIMAL(3, 2),
  
  created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);
```

### email_brand_tokens
Design system per venture (colors, typography, spacing).

```sql
CREATE TABLE email_brand_tokens (
  id TEXT PRIMARY KEY,
  venture_id UUID REFERENCES ventures(id),
  
  primary_color TEXT,
  secondary_color TEXT,
  font_family_headline TEXT,
  font_family_body TEXT,
  font_size_body INT,
  max_width INT,
  padding_h INT,
  border_radius INT,
  
  logo_url TEXT,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);
```

### email_analytics
Campaign performance metrics.

```sql
CREATE TABLE email_analytics (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  campaign_id UUID REFERENCES venture_campaigns(id),
  
  delivered_count INT,
  open_count INT,
  click_count INT,
  conversion_count INT,
  revenue DECIMAL(10, 2),
  
  open_rate DECIMAL(3, 2),
  click_rate DECIMAL(3, 2),
  conversion_rate DECIMAL(3, 2),
  
  cost_per_email DECIMAL(5, 2),
  roi DECIMAL(5, 2),
  
  calculated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);
```

## RLS Policies

Multi-tenant isolation per venture:

```sql
ALTER TABLE venture_campaigns ENABLE ROW LEVEL SECURITY;
ALTER TABLE venture_emails ENABLE ROW LEVEL SECURITY;

CREATE POLICY campaigns_select ON venture_campaigns
  FOR SELECT USING (
    venture_id IN (
      SELECT venture_id FROM user_venture_access WHERE user_id = auth.uid()
    )
  );
```

## Integration with IZA OS

**Data flow:**
- n8n workflows → venture_campaigns, venture_emails
- Resend webhooks → venture_emails (opens, clicks, bounces)
- Stripe webhooks → venture_emails.conversion_value
- Langfuse tracking → cost per email ($0.01 via Resend)

**Connected to:**
- Neo4j: venture→template, capability→template mappings
- Qdrant: semantic template recommendations
- Supabase Functions: compliance checks (GDPR, CAN-SPAM)
