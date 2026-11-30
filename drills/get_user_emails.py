def get_user_emails(users):
    emails = []
    for i in range(len(users)):
        if users[i]['active'] == True:
            emails.append(users[i]['email'])
    return emails
