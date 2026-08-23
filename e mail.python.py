import smtplib as s
ob = s.SMTP("smtp.gmail.com", 587)
ob.starttls()
ob.login("singhankur0618@gmail.com",
subject="sending email using python"
body="This is tutorial of sending email using python script in simple 
steps "
message="Subject:{}\n{}".format(subject, body)
#print(message)
list Of Adrress=["gajju9336@gmail.com", "ankursinghyadav605@gmail.com"]
ob.sendmail("singhankur0618@gmail.com", listOfAddress, message)
print("send successfully....")
ob.quit()import smtplib as s
ob = s.SMTP("smtp.gmail.com", 587)
ob.starttls()
ob.login("singhankur0618@gmail.com",
subject="sending email using python"
body="This is tutorial of sending email using python script in simple 
steps "
message="Subject:{}\n{}".format(subject, body)
#print(message)
list Of Adrress=["gajju9336@gmail.com", "ankursinghyadav605@gmail.com"]
ob.sendmail("singhankur0618@gmail.com", listOfAddress, message)
print("send successfully....")
ob.quit()