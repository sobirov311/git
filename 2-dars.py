# https://core.telegram.org/bots/api#sendmessage
import requests
def sec(text):
 print(f"---"*5,{text},"---"*5)
 sec('sendmessage')
token = "8237583362:AAEV73uiXJ7nqrbKng8-i1RxbH7anrq9Mno"
method = 'sendMessage'
response = requests.post(
    url=f'https://api.telegram.org/bot{token}/{method}',
    data={'chat_id': 7994008739, 'text': 'salom'}
).json()
print(response)

# sendDice
# sec("sendDice")
# token = "8237583362:AAEV73uiXJ7nqrbKng8-i1RxbH7anrq9Mno"
# method = 'sendDice'
# response = requests.post(
#     url=f'https://api.telegram.org/bot{token}/{method}',
#     data={'chat_id': 7713832087, 'text': '🎳'}
# ).json()
# print(response)


