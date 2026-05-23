from email_validator import validate_email, EmailNotValidError

def is_valid_email(email: str):

    try:
        # Validate email
        validated_email = validate_email(email)

        # Normalized email
        email = validated_email.email

        return {
            "success": True,
            "email": email
        }

    except EmailNotValidError as ex:
        return {
            "success": False,
            "message": str(ex)
        }