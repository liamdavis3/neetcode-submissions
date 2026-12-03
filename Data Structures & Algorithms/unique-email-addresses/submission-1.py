class Solution:
    def numUniqueEmails(self, emails: List[str]) -> int:
        unique = set()


        for i, email in enumerate(emails):
            email = email[0:email.find("@")].replace(".", "") + email[email.find("@"):]
            if "+" in email:
                email = email[0:email.find("+")] + email[email.find("@"):]
            print(email)            
            if email not in unique:
                unique.add(email)


        return len(unique)