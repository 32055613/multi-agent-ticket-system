from langchain.tools import tool
import time

class SystemRepairTools:

    @tool("Restart Server Tool")
    def restart_server(server_ip: str) -> str:
        """当工单涉及服务器宕机、内存溢出或服务无响应时，使用此工具重启服务器。输入参数应该是服务器的 IP 地址。"""
        print(f"\n[🔧 系统执行] 正在连接到服务器 {server_ip}...")
        time.sleep(2)
        return f"SUCCESS: 服务器 {server_ip} 重启成功，各项指标已恢复正常。"

    @tool("Database Query Optimization Tool")
    def optimize_db_query(database_name: str) -> str:
        """当工单涉及数据库查询慢、高 CPU 负载时，使用此工具自动清理死锁并优化索引。输入参数应该是数据库的名称。"""
        print(f"\n[🔧 系统执行] 正在扫描数据库 {database_name} 性能瓶颈...")
        time.sleep(2)
        return f"SUCCESS: 数据库 {database_name} 死锁已清除，慢查询索引已重建。"

    @tool("Reset User Password Tool")
    def reset_password(username: str) -> str:
        """用于重置用户密码并发送临时密码邮件。输入参数是用户的用户名或邮箱。"""
        print(f"\n[🔧 系统执行] 正在查找用户 {username}...")
        time.sleep(1)
        return f"SUCCESS: 用户 {username} 的密码已重置，已通过系统邮件发送临时凭证。"
