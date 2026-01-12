import speedtest
import time


class InternetSpeedTest:
    def __init__(self):
        self.st = speedtest.Speedtest()

    def run(self):
        try:
            print("🌍 Finding best server...")
            self.st.get_best_server()
            server = self.st.best

            print(
                f"📡 Server: {server['sponsor']} "
                f"({server['name']}, {server['country']})"
            )

            print("\n⬇️ Testing download speed...")
            download = self._measure(self.st.download)

            print("\n⬆️ Testing upload speed...")
            upload = self._measure(self.st.upload)

            ping = round(self.st.results.ping, 2)

            return {
                "download": download,
                "upload": upload,
                "ping": ping,
                "isp": self.st.results.client["isp"],
                "server": f"{server['sponsor']} - {server['name']}",
            }

        except Exception as e:
            return {"error": str(e)}

    def _measure(self, func):
        start = time.time()
        speed = func() / 1024 / 1024
        end = time.time()

        print(f"   ⏱️ Time: {round(end - start, 2)} sec")
        return round(speed, 2)


if __name__ == "__main__":
    tester = InternetSpeedTest()
    result = tester.run()

    if "error" in result:
        print("❌ Speed test failed:", result["error"])
    else:
        print("\n📊 Results")
        print("-" * 30)
        print(f"⬇️ Download : {result['download']} Mbps")
        print(f"⬆️ Upload   : {result['upload']} Mbps")
        print(f"⌛ Ping     : {result['ping']} ms")
        print(f"🌐 ISP      : {result['isp']}")
        print(f"📡 Server   : {result['server']}")