# 豆瓣电影Top250爬虫

这是一个简单的Python爬虫程序，用于抓取豆瓣电影Top250的电影名称和评分，并将结果保存为CSV文件。

## 功能

- 抓取豆瓣电影Top250的电影名称和评分
- 将抓取的数据保存为CSV文件
- 自动处理分页（共10页，每页25部电影）
- 添加请求延迟，避免IP被封

## 依赖项

运行此程序需要安装以下Python库：

```
requests
beautifulsoup4
```

### 使用uv管理依赖和虚拟环境

推荐使用uv来管理Python依赖和虚拟环境，它比pip更快、更安全：

#### 配置镜像源

项目已包含`uv.toml`配置文件，默认使用清华大学镜像源，并配置了阿里云、腾讯云和豆瓣作为备用镜像源。

您也可以通过以下方式手动设置镜像源：

1. 命令行临时设置：
```
uv pip install <package> --index-url https://pypi.tuna.tsinghua.edu.cn/simple
```

2. 在`pyproject.toml`中设置（适用于单个项目）：
```toml
[[tool.uv.index]]
url = "https://pypi.tuna.tsinghua.edu.cn/simple"
default = true
```

3. 创建或修改`uv.toml`配置文件（适用于全局设置）：
   - Windows: `%USERPROFILE%\.uv\uv.toml`
   - Linux/macOS: `~/.uv/uv.toml`
   
   项目中提供了`global_uv.toml`文件作为全局配置示例，您可以将其复制到上述位置。

4. 测试镜像源配置是否生效：
```
python test_mirror.py
```

#### 创建并激活虚拟环境

在Windows命令提示符(CMD)中：
```
activate_venv.bat
```

在PowerShell中：
```
.\activate_venv.ps1
```

手动创建和激活虚拟环境：
```
# 创建虚拟环境
uv venv .venv

# 激活虚拟环境 (Windows CMD)
.venv\Scripts\activate.bat

# 激活虚拟环境 (PowerShell)
.venv\Scripts\Activate.ps1

# 激活虚拟环境 (Linux/macOS)
source .venv/bin/activate
```

#### 安装依赖

在激活的虚拟环境中安装依赖：
```
uv pip install -e .
```

或者从requirements.txt安装：
```
uv pip install -r requirements.txt
```

### 使用pip安装依赖

如果您没有安装uv，也可以使用pip：

```
pip install requests beautifulsoup4
```

## 使用方法

1. 确保已安装所有依赖项
2. 运行程序：

```
python douban_crawler.py
```

3. 程序执行完成后，将在同目录下生成`douban_top250.csv`文件

## 注意事项

- 请合理使用爬虫，避免对目标网站造成过大负担
- 豆瓣网站可能会限制频繁的访问，如遇到访问受限，可以尝试增加`time.sleep()`的时间
- 网站结构可能会变化，如果程序无法正常工作，可能需要更新HTML解析部分

## 输出示例

生成的CSV文件包含两列：`名称`和`评分`，示例内容如下：

```
名称,评分
肖申克的救赎,9.7
霸王别姬,9.6
阿甘正传,9.5
...
```