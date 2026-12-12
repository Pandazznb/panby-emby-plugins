# Panby Emby 官方插件仓库

GitHub 仓库地址：

```text
https://github.com/Pandazznb/panby-emby-plugins
```

该仓库是 Panby Emby 的默认官方插件来源，在插件中心标记为“官方”且不能删除。
应用目录中的 `plugin-development/official` 是同一份离线快照，用于首次启动和
网络不可用时的恢复。

## 仓库结构

```text
.
├── plugins.json
└── plugins/
    └── rt-interface/
        ├── plugin.json
        ├── plugin.py
        └── README.md
```

`plugins.json` 使用 PE Plugin SDK v1 的仓库索引格式：

```json
{
  "schemaVersion": 1,
  "plugins": [
    {
      "id": "panby.rt-interface",
      "path": "plugins/rt-interface"
    }
  ]
}
```

插件中心刷新官方仓库时，会从 GitHub 下载最新目录。官方插件首次初始化时会安装
并启用默认插件；后续启动会保留管理员设置的启停状态，不会覆盖手动停用选择。
