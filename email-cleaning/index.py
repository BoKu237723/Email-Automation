import re

# Define allowed domains
ALLOWED_DOMAINS = {
    '@gmail.com',
    '@outlook.com',
    '@hotmail.com',
    '@proton.me',
    '@icloud.com',
    '@yahoo.com'
}

def is_valid_email(email):
    """
    Check if email has one of the allowed domains.
    Returns True if valid, False otherwise.
    """
    email = email.strip().lower()
    
    # Check if email ends with any of the allowed domains
    for domain in ALLOWED_DOMAINS:
        if email.endswith(domain):
            # Basic email validation: should have something before the @
            local_part = email[:-len(domain)]
            if local_part and '@' not in local_part:
                return True
    return False

def process_emails():
    """
    Process emails from emails.txt, categorize them into cleaned, duplicate, and removed.
    """
    try:
        # Read all emails from the file
        with open('emails.txt', 'r', encoding='utf-8') as f:
            raw_emails = [line.strip() for line in f if line.strip()]
        
        # Track emails
        cleaned_set = set()      # Store unique valid emails
        duplicates = []          # Store duplicate emails
        removed = []             # Store invalid emails
        
        for email in raw_emails:
            email_lower = email.lower()
            
            if is_valid_email(email_lower):
                if email_lower in cleaned_set:
                    # This is a duplicate of a valid email
                    duplicates.append(email)
                else:
                    # New valid email
                    cleaned_set.add(email_lower)
            else:
                # Invalid email format
                removed.append(email)
        
        # Write cleaned emails (unique valid ones)
        with open('cleaned.txt', 'w', encoding='utf-8') as f:
            for email in sorted(cleaned_set):  # Sort for consistency
                f.write(email + '\n')
        
        # Write duplicate emails
        with open('duplicate.txt', 'w', encoding='utf-8') as f:
            for email in duplicates:
                f.write(email + '\n')
        
        # Write removed emails (invalid ones)
        with open('removed.txt', 'w', encoding='utf-8') as f:
            for email in removed:
                f.write(email + '\n')
        
        # Print summary
        print(f"Processing complete!")
        print(f"Total emails processed: {len(raw_emails)}")
        print(f"Unique valid emails saved to cleaned.txt: {len(cleaned_set)}")
        print(f"Duplicate emails saved to duplicate.txt: {len(duplicates)}")
        print(f"Invalid emails saved to removed.txt: {len(removed)}")
        
    except FileNotFoundError:
        print("Error: emails.txt not found in the current directory.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    process_emails()