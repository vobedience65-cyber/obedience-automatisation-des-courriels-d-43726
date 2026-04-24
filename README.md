# Automatisation des courriels de prospection (ProspectGen)

A lightweight Python framework for automated, personalized cold email outreach with anti-spam delays.

# Scaling Outreach with ProspectGen Automation

Cold emailing at scale requires a balance between volume and personalization to avoid spam filters and increase conversion rates. ProspectGen leverages Python and SMTP protocols to automate the delivery of tailored messages based on lead datasets.

### The Technical Architecture

The system operates on three pillars: data ingestion (CSV/JSON), dynamic template rendering, and rate-limited transmission. To prevent IP blacklisting, the implementation includes a randomized delay between sends, simulating human behavior.

### Key Implementation Details

1. **SMTP Configuration**: Using `smtplib`, the script establishes a secure TLS connection. For production, use dedicated transactional email providers (SendGrid, Mailgun) rather than Gmail to ensure high deliverability.
2. **Dynamic Interpolation**: The code iterates through a lead list, replacing placeholders (e.g., `{name}`) with actual data. This ensures each recipient feels the email was written specifically for them.
3. **Error Handling**: The script wraps the sending logic in a try-except block to log failed deliveries without crashing the entire sequence.

### Optimization Tips

- **Warm-up**: Gradually increase your daily volume over 14 days.
- **SPF/DKIM/DMARC**: Ensure your DNS records are correctly configured to verify your sender identity.
- **A/B Testing**: Vary the subject lines across different segments of your lead list to optimize open rates.

Below is the functional core of the ProspectGen engine.