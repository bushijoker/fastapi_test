import subprocess
import sys
import shutil

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session


# 创建数据库引擎
db_host = "localhost"
db_port = 3306
db_name = "fastapi_db"
db_user_name = "root"
db_password = "root"
url = f"mysql+pymysql://{db_user_name}:{db_password}@{db_host}:{db_port}/{db_name}?charset=utf8mb4"
engine = create_engine(url, echo=True)

# 配置会话工厂
engine = create_engine(url)
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)

# 生成模型类
def table_2_model(run=False):
 """将数据库表映射为Python类"""
 if not run:
  return
 
 # 检查 sqlacodegen 是否已安装
 if not shutil.which("sqlacodegen"):
  print("错误: sqlacodegen 未安装")
  print("请使用以下命令安装:")
  print("pip install sqlacodegen")
  return
 
 output_path = "table_2_models.py"

 venv_python = sys.executable
 print("当前使用的Python路径：", venv_python)

 # sqlacodegen 3.x 版本直接使用命令行工具,而不是 -m 方式
 cmd = ["sqlacodegen", url]
 print(f"执行命令: {' '.join(cmd)}")
 
 result = subprocess.run(
  cmd, 
  capture_output=True, 
  text=True,
  encoding="utf-8",
  errors="ignore"
 )

 # 打印执行结果
 print("=== 命令执行结果 ===")
 print(f"返回码（0=成功，非0=失败）：{result.returncode}")
 
 if result.stdout:
  print(f"标准输出：\n{result.stdout}")
 else:
  print("标准输出为空")
  
 if result.stderr:
  print(f"错误输出：\n{result.stderr}")
 else:
  print("错误输出为空")

 if result.returncode == 0 and result.stdout:
  with open(output_path, "w", encoding="utf-8") as f:
   f.write(result.stdout)
  print(f"\n✓ 模型已成功生成到: {output_path}")
 else:
  print("\n✗ 模型生成失败")
  if result.returncode != 0:
   print(f"  返回码: {result.returncode}")
  if not result.stdout and not result.stderr:
   print("  提示: 可能是 sqlacodegen 未正确安装")
   print("  请尝试手动运行: pip install sqlacodegen")

if __name__ == "__main__":
 table_2_model(run=True)