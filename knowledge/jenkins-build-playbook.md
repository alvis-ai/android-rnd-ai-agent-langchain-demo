# Jenkins Build Triage Playbook

- 优先区分环境问题、依赖问题、编译错误、单测失败、签名问题和产物上传问题。
- 如果是 Gradle 依赖问题，先检查仓库、代理、版本锁和缓存状态。
- 如果是 Kotlin / Java 编译错误，先关注最近变更、接口签名变更和资源引用。
- 如果是 Android 构建失败，需检查 manifest merge、resource merge、proguard、flavor 配置。
- 输出排查建议时，优先给出最短路径。
