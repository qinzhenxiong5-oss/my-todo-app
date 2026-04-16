from flask import Flask, request, jsonify
from flask_cors import CORS
import pymysql

app = Flask(__name__)
# 👇 【核心改变】：雇佣专业安保公司，全自动处理跨域和 OPTIONS 请求
CORS(app)

# 数据库连接配置
db_config = {
    "host": "127.0.0.1",
    "user": "root",
    "password": "20060108",    # 👈 你的密码已经配置好了
    "database": "todo_db",
    "charset": "utf8mb4"
}

def get_db_connection():
    return pymysql.connect(**db_config)

@app.route('/get_tasks', methods=['GET'])
def get_tasks():
    conn = get_db_connection()
    try:
        with conn.cursor(pymysql.cursors.DictCursor) as cursor:
            cursor.execute("SELECT * FROM tasks")
            results = cursor.fetchall()
        return jsonify(results)
    finally:
        conn.close()

@app.route('/add_task', methods=['POST'])
def add_task():
    data = request.json
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            sql = "INSERT INTO tasks (id, name) VALUES (%s, %s)"
            cursor.execute(sql, (data['id'], data['name']))
        conn.commit()
        return jsonify({"status": "success", "message": "已永久存入数据库！"})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)})
    finally:
        conn.close()

# 👇 纯粹的 DELETE 逻辑，不再需要你亲自处理 OPTIONS 啦
@app.route('/delete_task/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    conn = get_db_connection()
    try:
        with conn.cursor() as cursor:
            sql = "DELETE FROM tasks WHERE id = %s"
            cursor.execute(sql, (task_id,))
        conn.commit()
        return jsonify({"status": "success", "message": "已从数据库彻底销毁！"})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)})
    finally:
        conn.close()

if __name__ == '__main__':
    app.run(port=5000)