# 三种命名空间
# 1. local namespace
# 2. global namespace
# 3. built-in namespace
# 查找顺序为： local -> global -> build-in


# 作用域
# 1. local - 当前函数的局部作用域
# 2. enclosing - 包含当前函数的外部函数的作用域
# 3. global - 当前模型的全局作用域
# 4. built-in - python 内置的作用域
# 查找顺序为: local -> enclosing -> global -> built-in

# 关键字
# global - 局部引用全局变量
# nonlocal -

num = 1
def fun1():
    global num   # 使用global 变量
    print(num + 1)
    num = 123
    print(num)
fun1()
print(num)
# 2
# 123
# 123

def outer():
    num = 10
    def inner():
        nonlocal num # 修改上层变量值， 如果去掉这行，最后输入10
        num = 100
        print(num)
    inner()
    print(num)
outer()
# 100
# 100


# 虚拟环境

#工具名称       	类型	            Python版本支持	安装方式	                特点          	        适用场景
#venv（推荐）	内置模块	        ≥ 3.3	        无需安装，内置	        轻量级、官方推荐、使用简单	通用开发、日常项目
#virtualenv	    第三方工具	    2.x 和 3.x	    pip install virtualenv	功能丰富、兼容多版本	    需要兼容旧版本或高级功能
#conda	        Anaconda自带	    2.x 和 3.x	    随Anaconda/Miniconda安装	跨语言包管理、数据科学生态	数据科学、机器学习项目
#若需更老版本支持，可使用 virtualenv（Python 2兼容）：

# 进入项目目录
#mkdir my_project && cd my_project

# 创建虚拟环境（命名为'.venv'是常见约定）
#python3 -m venv .venv

# 参数说明：
# -m venv：使用 venv 模块
# .venv：虚拟环境的名称（可以自定义）


# .venv/
# ├── bin/            # 在 Unix/Linux 系统上
# │   ├── activate    # 激活脚本
# │   ├── python      # 环境 Python 解释器
# │   └── pip         # 环境的 pip
# ├── Scripts/        # 在 Windows 系统上
# │   ├── activate    # 激活脚本
# │   ├── python.exe  # 环境 Python 解释器
# │   └── pip.exe     # 环境的 pip
# └── Lib/            # 安装的第三方库


# 退出和删除虚拟环境
# 确保已退出环境
# deactivate
#
# # 删除目录
# rm -rf .venv  # Linux/macOS
# del /s /q .venv  # Windows (命令提示符)

# 国内镜像
# pip install -i https://pypi.tuna.tsinghua.edu.cn/simple package_name