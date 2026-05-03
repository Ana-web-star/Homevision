import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

username = 'Ana_Balan_server'
password = 'i8iGzOxf7efV374H'
msg = MIMEMultipart('mixed')

sender = 'ana.balan@mesota.ro'
recipient = 'ana_balan@outlook.com'

msg['Subject'] = 'Alerta!'
msg['From'] = sender
msg['To'] = recipient

text_message = MIMEText('Alertă! ', 'plain')
msg.attach(text_message)

mailServer = smtplib.SMTP('mail.smtp2go.com', 2525) #  8025, 587 and 25 can also be used. 
mailServer.ehlo()
mailServer.ehlo()
mailServer.login(username, password)
mailServer.sendmail(sender, recipient, msg.as_string())
mailServer.close()