import argparse
import pandas as pd
from datetime import datetime

def generate_domains(count):
    domain = "a1h91ecnmw3isq-ats.iot.us-west-1.amazonaws.com"
    domains = [domain] * count
    return pd.DataFrame({"mqtt_host": domains})

def main():
    parser = argparse.ArgumentParser(description="Generate AWS IoT endpoint domains into CSV.")
    parser.add_argument("-n", "--number", type=int, required=True, help="Number of domains to generate.")
    args = parser.parse_args()

    # 生成文件名：日期+数量.csv，例如 20250523_10.csv
    today = datetime.now().strftime("%Y%m%d")
    filename = f"master_{today}_{args.number}.csv"

    # 生成数据并保存
    df = generate_domains(args.number)
    df.to_csv(filename, index=False)
    print(f"Generated {args.number} domains and saved to {filename}")

if __name__ == "__main__":
    main()
