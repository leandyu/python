import re
import subprocess

# subprocess.run 可以执行一个外部命令，并等待命令完成
result = subprocess.run(["ls", "-l"], capture_output=True, text=True)
print(result.stdout)

try:
    result = subprocess.run(["ls", "nonexisten_file"], capture_output=True, text=True, check=True)
except subprocess.CalledProcessError as e:
    print(f"command failed with return code: {e.returncode}")
    print(f"error message: {e.stderr}")

# subprocess.Popen 提供更底层的接口，允许更灵活地控制子进程
# 可以使用Popen来启动一个子进程，并在后台运行它或与之进行交互
process = subprocess.Popen(['ping','baidu.com', '-t 3'], stdout=subprocess.PIPE, text=True)
while True:
    output = process.stdout.readline()
    if output == '' and process.poll() is not None:
        break
    if output:
        print(output.strip())
return_code = process.poll()
print(f"process finished with return code {return_code}")


# 使用管道 - 允许使用管道将多个命令连在一起
p1 = subprocess.Popen(['ls', '-l'], stdout=subprocess.PIPE, text=True)
p2 = subprocess.Popen(['grep', '.py'], stdin=p1.stdout, stdout=subprocess.PIPE, text=True)
output = p2.communicate()[0]
print(output)
