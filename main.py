import time
import requests
# 防止断网版

while True:  # 循环检测
    try:
        status = requests.get('https://baidu.com/')  # 测试拉取首页是否成功，可以更换成其他网站
        print(status.status_code)
        time.sleep(30)  # 如果成功，30S后再次检测网络是否通畅
    except:  # 若网络不通，尝试网络注册
        try:
            time.sleep(10)
            # 测试拉取首页是否成功，可以更换成其他网站
            status = requests.get('https://bilibili.com/')
            print(status.status_code)
            time.sleep(30)  # 如果成功，30S后再次检测网络是否通畅
        except:
            try:
                time.sleep(10)
                # 测试拉取首页是否成功，可以更换成其他网站
                status = requests.get('https://www.gov.cn/')
                print(status.status_code)
                time.sleep(30)  # 如果成功，30S后再次检测网络是否通畅
            except:
                try:  # 尝试认证
                    url = 'http://IP/###'  # 更改这里的URL到你的实际认证网址，POST表单传到什么网站就用这个
                    data = {
                        "DDDDD": "123456789@ISP",
                        "upass": "123456",
                        "R1": "0",
                        "R2": "",
                        "R3": "0",
                        "R6": "0",
                        "para": "00",
                        "0MKKey": "123456",
                        "buttonClicked": "",
                        "redirect_url": "",
                        "err_flag": "",
                        "username": "",
                        "password": "",
                        "user": "",
                        "cmd": "",
                        "Login": "",
                    }  # 发送表单。请修改表单信息
                    # 这里的表单信息是啥就传啥，基本上都是不一样的，不必担心
                    conn = requests.post(url=url, data=data)  # 发送请求
                    time.sleep(15)  # 15S秒后再次尝试拉取首页来测试网络，如果不通，继续认证并循环
                except:  # 如果认证失败再次尝试检测网络并认证
                    print("timeout!")
                    continue
    time.sleep(30)
    # 以上sleep语句为了避免频繁请求，可适当更改


# 单次认证版

while True:  # 循环检测
    try:
        status1 = requests.get('https://baidu.com/')  # 测试拉取首页是否成功，可以更换成其他网站
        print(status1.status_code)
        time.sleep(30)  # 如果成功，30S后再次检测网络是否通畅
    except:  # 若网络不通，尝试网络注册
        try:
            # 测试拉取首页是否成功，可以更换成其他网站
            status2 = requests.get('https://bilibili.com/')
            print(status2.status_code)
            time.sleep(30)  # 如果成功，30S后再次检测网络是否通畅
        except:
            try:
                # 测试拉取首页是否成功，可以更换成其他网站
                status = requests.get('https://www.gov.cn/')
                print(status.status_code)
                time.sleep(30)  # 如果成功，30S后再次检测网络是否通畅
            except:
                print("Fail!")
                try:
                    urllogout = 'http://IP&URL'  # 这里写入注销GET地址
                    disconn = requests.get(url=urllogout)
                    time.sleep(15)  # 防止认证服务器速率限制，等待15S
                    urllogin = 'http://IP&URL'  # 这里写入认证GET地址
                    conn = requests.get(url=urllogin)
                    print('Try to login the net successfully!')
                except:  # 如果认证失败再次重新检测并认证
                    continue
        time.sleep(30)
