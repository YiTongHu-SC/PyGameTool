from googletrans import Translator

translator = Translator()
result = translator.translate('你好，世界', src='zh-cn', dest='en')
print(result.text)