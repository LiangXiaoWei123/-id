
# 1. 无需加载idf环境

# 2. 需要这两个版本的工具(如果出现模块未找到的错误)：

```
pip list
```

```
pip install esp-matter-mfg-tool==1.0.4
```

```
pip install esp-secure-cert-tool==1.0.1 
```

# 3. 运行命令
可以查看本目录中 操作指令.md

示例：

需求：需要生成3251个id

1. 生成 .csv 文件
```
python tools/generate_domains_csv.py -n 3251
```
命令执行结果：生成一个master_日期_数量.csv的文件夹

2. 生成相应的id文件
```
python tools/sources/mfg_tool.py -n 1 -cn Espressif -cd ./test-CD-15D6-1234-250523.der --csv ./keys.csv --mcsv master_20260515_3251.csv -v 0x15D6 --vendor-name "SofaBaton" -p 0x1234 --product-name "SofaBatonX2" --hw-ver 1 --hw-ver-str v1.0
```
执行结果：生成3251给id，存放在out目录下

把out文件打包，交给相应的人

