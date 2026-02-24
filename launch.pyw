import os
import subprocess
import sys

def get_base_path():
    """
    获取程序的基础路径。
    如果是打包后的exe，返回exe所在的目录；
    如果是直接运行py，返回脚本所在的目录。
    """
    if getattr(sys, 'frozen', False):
        # 打包成exe后的路径
        return os.path.dirname(sys.executable)
    else:
        # 直接运行py脚本的路径
        return os.path.dirname(os.path.abspath(__file__))

def main():
    # 1. 获取程序所在目录
    base_path = get_base_path()
    
    # 2. 切换工作环境到该路径
    # 这样后续运行 exe 时，系统会自动在当前目录查找
    os.chdir(base_path)
    
    # 定义要运行的程序名
    exe_name = "window.exe"

    try:
        # 第一条命令：start window.exe
        # Popen 相当于 start，不等待直接执行下一步
        subprocess.Popen(
            exe_name,
            creationflags=subprocess.CREATE_NO_WINDOW,
            shell=True
        )

        # 第二条命令：wp.exe add --wait --fullscreen --name gaokao_countdown
        wp_command = [
            "wp.exe",
            "add",
            "--wait",
            "--fullscreen",
            "--name",
            "gaokao_countdown"
        ]
        
        # 运行 wp.exe，不显示窗口，并等待
        subprocess.run(
            wp_command,
            creationflags=subprocess.CREATE_NO_WINDOW
        )

    except Exception as e:
        # 静默运行，不弹窗报错
        pass

if __name__ == "__main__":
    main()
