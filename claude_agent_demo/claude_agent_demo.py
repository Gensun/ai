import os
import click
from react_agent import ReActAgent

def read_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        return f.read()
    
def write_file(file_path, content):
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content.replace('\\n', '\n'))
    return f"已写入文件 {file_path} 的内容。"

def run_terminal_command(command):
    import subprocess
    run_result = subprocess.run(command, shell=True, capture_output=True, text=True)
    return "执行成功" if run_result.returncode == 0 else run_result.stderr


@click.command()
@click.argument('project_directory',
                type=click.Path(file_okay=False, dir_okay=True))
def main(project_directory):
    if not os.path.exists(project_directory):
        os.makedirs(project_directory)
        
    project_directory = os.path.abspath(project_directory)
    tools = [read_file, write_file, run_terminal_command]
    
    agent = ReActAgent(
        tools=tools,
        model="deepseek-chat",
        project_directory=project_directory
    )
    
    task = input("请输入你想让AI完成的任务：")
    result = agent.run(task)
    print(f"\n\n任务完成，结果如下：\n{result}")

if __name__ == "__main__":
    main()
    