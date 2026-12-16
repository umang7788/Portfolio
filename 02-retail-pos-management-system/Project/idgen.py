# ID Generator
# Prefix - a string that identifies the type of ID (ADM, CASH, PAY, TRANS)
# Counter - a number that increments each time you create a new ID

def next_id(prefix, counter):
    return f"{prefix}{counter:02d}" # Returns a format string using f-string formatting
