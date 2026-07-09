def generate_performance_email():
    html_content = """
    <html>
    <body style="font-family: Arial, sans-serif; margin: 20px; padding: 20px; background-color: #F8FAFC;">
        <div style="max-width: 600px; background: white; padding: 30px; border-radius: 12px; border-top: 8px solid #334FE0;">
            <h2 style="color: #334FE0;">📊 Bluestock Weekly Analytics Digest</h2>
            <p>Here is your automated mutual fund platform operational summary for this week:</p>
            <table style="width: 100%; border-collapse: collapse; margin-top: 20px;">
                <tr style="background-color: #F1F5F9;"><th style="padding: 10px; text-align: left;">Metric</th><th style="padding: 10px; text-align: right;">Status</th></tr>
                <tr><td style="padding: 10px; border-bottom: 1px solid #E2E8F0;">Industry Total AUM</td><td style="padding: 10px; border-bottom: 1px solid #E2E8F0; text-align: right; font-weight: bold; color: #334FE0;">₹81L Cr</td></tr>
                <tr><td style="padding: 10px; border-bottom: 1px solid #E2E8F0;">At-Risk SIP Accounts</td><td style="padding: 10px; border-bottom: 1px solid #E2E8F0; text-align: right; font-weight: bold; color: #EF4444;">1,332 Flagged</td></tr>
            </table>
            <p style="margin-top: 30px; font-size: 12px; color: #94A3B8;">Automated Report System Asset. Do not reply directly.</p>
        </div>
    </body>
    </html>
    """
    print("---  GENERATING AUTOMATED HTML PERFORMANCE EMAIL TEMPLATE ---")
    print("HTML Template compiled ready for distribution arrays.")
    return html_content

if __name__ == "__main__":
    generate_performance_email()