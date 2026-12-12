"""Panby Emby official interface switcher."""

from __future__ import annotations


class Plugin:
    name = "接口中心"
    version = "1.0.0"

    def on_load(self, context):
        context.log("info", "接口中心插件已加载")

    def on_enable(self, context):
        context.log("info", "接口中心插件已启用")

    def handle_action(self, name, payload, context):
        if name == "apply":
            return context.call("rt.interface.apply", payload or {})
        if name == "test":
            return context.call("rt.interface.test", {})
        raise RuntimeError(f"未知动作：{name}")

    def handle_query(self, name, payload, context):
        if name == "status":
            return context.call("rt.interface.status", {})
        raise RuntimeError(f"未知查询：{name}")

    def on_disable(self, context):
        context.log("info", "接口中心插件已停用")

    def on_unload(self, context):
        context.log("info", "接口中心插件已卸载")
