

class phone:
    price = 1200
    color = 'blue'
    brand = 'samsun' 
    features = ['camera', 'speaker', 'hammer']

    def call(self):
        print('calling someone i donot kenow')


    def send_sms(self,phone, sms):
        text = f"sending sms to {phone} and sms {sms}"
        return text


my_phone = phone()
print(my_phone.features)
my_phone.call()
result = my_phone.send_sms(8801313287831, 'Looking Nice')
#print(my_phone)
print(result)
