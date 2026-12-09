
class Solution:
    def numUniqueEmails(self, emails: List[str]) -> int:

        unique = set()

        for email in emails:

            local, domain = email.split('@')

            # Ignore everything after +
            local = local.split('+')[0]

            # Remove all dots
            local = local.replace('.', '')

            # Create normalized email
            new_email = local + '@' + domain

            unique.add(new_email)

        return len(unique)
