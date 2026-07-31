from fastapi_mail import (
    FastMail,
    MessageSchema,
    ConnectionConfig,
    MessageType,
)

import logging

from app.core.config import settings


# ==========================================================
# Logger
# ==========================================================

logger = logging.getLogger(__name__)


# ==========================================================
# Mail Configuration
# ==========================================================

conf = ConnectionConfig(

    MAIL_USERNAME=settings.MAIL_USERNAME,

    MAIL_PASSWORD=settings.MAIL_PASSWORD,

    MAIL_FROM=settings.MAIL_FROM,

    MAIL_PORT=settings.MAIL_PORT,

    MAIL_SERVER=settings.MAIL_SERVER,

    MAIL_STARTTLS=settings.MAIL_STARTTLS,

    MAIL_SSL_TLS=settings.MAIL_SSL_TLS,

    USE_CREDENTIALS=True,

)


class EmailService:
    """
    ==========================================================
    Enterprise Email Service

    Features

    ✓ Professional HTML Templates
    ✓ Centralized Email Sender
    ✓ Password Reset Emails
    ✓ Email Verification
    ✓ Logging
    ✓ Production Ready
    ✓ Consistent Branding

    ==========================================================
    """

    APP_NAME = "AI Resume Screening System"

    PRIMARY_COLOR = "#2563EB"

    SUCCESS_COLOR = "#16A34A"

    WARNING_COLOR = "#F59E0B"

    SUPPORT_EMAIL = settings.MAIL_FROM

    # ==========================================================
    # Common HTML Layout
    # ==========================================================

    @staticmethod
    def _build_template(

        title: str,

        message: str,

        button_text: str,

        button_link: str,

        button_color: str,

        footer_message: str,

    ) -> str:
                return f"""
<!DOCTYPE html>

<html>

<head>

<meta charset="UTF-8">

<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>{title}</title>

</head>

<body
style="
margin:0;
padding:0;
background:#F3F4F6;
font-family:Segoe UI,Arial,sans-serif;
">

<table
width="100%"
cellpadding="0"
cellspacing="0"
style="padding:40px 0;"
>

<tr>

<td align="center">

<table
width="650"
cellpadding="0"
cellspacing="0"
style="
background:#FFFFFF;
border-radius:12px;
overflow:hidden;
box-shadow:0 8px 30px rgba(0,0,0,.08);
">

<!-- ========================================= -->
<!-- Header -->
<!-- ========================================= -->

<tr>

<td
style="
background:{button_color};
padding:28px;
text-align:center;
">

<h1
style="
margin:0;
color:white;
font-size:28px;
font-weight:bold;
">

{EmailService.APP_NAME}

</h1>

</td>

</tr>

<!-- ========================================= -->
<!-- Content -->
<!-- ========================================= -->

<tr>

<td style="padding:40px;">

<h2
style="
margin-top:0;
color:#111827;
">

{title}

</h2>

<p
style="
font-size:16px;
line-height:1.8;
color:#374151;
">

{message}

</p>

<div
style="
margin-top:40px;
margin-bottom:40px;
text-align:center;
">

<a

href="{button_link}"

style="
display:inline-block;
padding:16px 34px;
background:{button_color};
color:white;
text-decoration:none;
border-radius:8px;
font-size:16px;
font-weight:600;
">

{button_text}

</a>

</div>

<p
style="
font-size:14px;
color:#6B7280;
line-height:1.8;
">

{footer_message}

</p>

<hr
style="
margin-top:35px;
border:none;
border-top:1px solid #E5E7EB;
">

<p
style="
font-size:13px;
color:#9CA3AF;
line-height:1.8;
">

If the button does not work, copy and paste the URL below into your browser.

</p>

<p
style="
font-size:13px;
word-break:break-all;
color:#2563EB;
">

{button_link}

</p>

</td>

</tr>

<!-- ========================================= -->
<!-- Footer -->
<!-- ========================================= -->

<tr>

<td
style="
background:#F9FAFB;
padding:24px;
text-align:center;
font-size:13px;
color:#6B7280;
">

<strong>

{EmailService.APP_NAME}

</strong>

<br><br>

Support:
{EmailService.SUPPORT_EMAIL}

<br><br>

© 2026 {EmailService.APP_NAME}

<br>

All Rights Reserved.

</td>

</tr>

</table>

</td>

</tr>

</table>

</body>

</html>
"""
    # ==========================================================
    # Send Email
    # ==========================================================

    @staticmethod
    async def send_email(
        email: str,
        subject: str,
        body: str,
    ):

        try:

            # ==========================================
            # Create Message
            # ==========================================

            message = MessageSchema(

                subject=subject,

                recipients=[email],

                body=body,

                subtype=MessageType.html,

            )

            # ==========================================
            # Initialize FastMail
            # ==========================================

            fast_mail = FastMail(conf)

            # ==========================================
            # Send Email
            # ==========================================

            await fast_mail.send_message(
                message
            )

            logger.info(

                "Email successfully sent to %s",

                email,

            )

            return True

        except Exception as e:

            logger.exception(

                "Failed to send email to %s",

                email,

            )

            raise RuntimeError(

                f"Unable to send email: {str(e)}"

            )

    # ==========================================================
    # Password Reset Email
    # ==========================================================

    @staticmethod
    async def send_password_reset_email(
        email: str,
        reset_link: str,
    ):    
        # ==================================================
        # Email Content
        # ==================================================

        title = "Reset Your Password"

        message = (
            "We received a request to reset the password "
            "for your recruiter account."
            "<br><br>"
            "If you made this request, click the button below "
            "to create a new password."
            "<br><br>"
            "If you did not request a password reset, "
            "you can safely ignore this email."
        )

        footer_message = (
            "This password reset link will expire "
            "in <strong>30 minutes</strong> for security reasons."
        )

        # ==================================================
        # Build HTML Template
        # ==================================================

        body = EmailService._build_template(

            title=title,

            message=message,

            button_text="Reset Password",

            button_link=reset_link,

            button_color=EmailService.PRIMARY_COLOR,

            footer_message=footer_message,

        )

        # ==================================================
        # Send Email
        # ==================================================

        await EmailService.send_email(

            email=email,

            subject="Reset Your Password",

            body=body,

        )

        logger.info(

            "Password reset email sent to %s",

            email,

        )

    # ==========================================================
    # Email Verification
    # ==========================================================

    @staticmethod
    async def send_verification_email(
        email: str,
        verification_link: str,
    ): 
        # ==================================================
        # Email Content
        # ==================================================

        title = "Verify Your Email Address"

        message = (
            "Thank you for creating your recruiter account."
            "<br><br>"
            "Before you can access your dashboard, "
            "please verify your email address by clicking "
            "the button below."
            "<br><br>"
            "Verifying your email helps us protect your "
            "account and keeps your information secure."
        )

        footer_message = (
            "This verification link will expire in "
            "<strong>24 hours</strong>."
            "<br><br>"
            "If you did not create an account, "
            "you may safely ignore this email."
        )

        # ==================================================
        # Build HTML Template
        # ==================================================

        body = EmailService._build_template(

            title=title,

            message=message,

            button_text="Verify Email",

            button_link=verification_link,

            button_color=EmailService.SUCCESS_COLOR,

            footer_message=footer_message,

        )

        # ==================================================
        # Send Email
        # ==================================================

        await EmailService.send_email(

            email=email,

            subject="Verify Your Email Address",

            body=body,

        )

        logger.info(

            "Verification email sent to %s",

            email,

        )                  