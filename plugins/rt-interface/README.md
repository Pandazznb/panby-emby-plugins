# 接口中心

Panby Emby 官方插件，用于切换当前使用的接口程序。

当前支持：

- `Resource Tool HTTP`：连接 Resource Tool 提供的 HTTP 接口。
- `Mock 演示`：使用本地模拟数据，不连接外部服务。

每次只能启用一种接口程序。RT 地址、用户名、密码、Token 和字段映射仍由
Panby Emby 的配置存储管理，插件只通过受权限保护的 Host API 读取脱敏状态、
测试连接和提交切换请求。插件不会读取密码或 Token 明文。
