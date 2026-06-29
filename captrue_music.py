# 爬取音频 使用类获取 粉功能
# 1.获取地址
# 2.发送请求获取数据
# 3.保存数据
import requests


class Capture:
    url = "https://m804.music.126.net/20260526202506/96300f0033a1db52b4543e31540c0100/jdyyaac/obj/w5rDlsOJwrLDjj7CmsOj/56847919514/814f/b470/b463/63b67fb833bb12314fff2cfc63de8751.m4a?vuutv=zPH3Rtjkjw4GudqoKQ0et/jUsUlDoonc//j9iPrsSBPJLgPTkAj7QvBO4HYS8sU3zEapy9KunQPDKhSF1VlXb5LtyZyYrvCvTqnGeLJVTOw=&authSecret=0000019e64280a220f7c0a64e78b0006"

    def request(self):
        r = requests.get(self.url)  # 发送请求
        return r.content  # 返回数据

    def wb(self, content):
        with open("别看我只是一只羊.mp3", "wb") as f:
            f.write(content)
        print("爬取成功！")


caputure = Capture()
content = caputure.request()
caputure.wb(content)
