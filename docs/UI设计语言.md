# UI 设计语言

主题源位于 template/src/desktop_demo/ui/theme.py。颜色页读取同一份数据。新主题要同时提供 LIGHT 与 DARK 对应的全部键。

| 用途 | 规则 |
|---|---|
| 背景 | bg 用于工作区，panel 用于内容和表单，soft 用于辅助区域 |
| 文字 | ink 为正文，muted 为说明，disabled 为不可操作项 |
| 操作 | accent 为主操作，hover 和 pressed 表示按压过程，focus 用于键盘焦点 |
| 反馈 | success、warning、danger 同时配文字，tint 表示当前项 |
| 字体 | 正文 10 pt，分组标题 16 px，页面标题 24 px，优先 Segoe UI 和微软雅黑 UI |
| 尺寸 | 控件最小内容高度 24、上下内边距各 3、边框各 1，常规高度至少 32 逻辑像素 |
| 形状 | 控件圆角 5，面板圆角 10，控件间距优先 8 或 12，区块间距 16 或 24 |

使用 button(text, role) 生成 primary、secondary、danger、text 四种按钮。ComboBox 见 ui/combo_box.py，适用于单行纯文本选项。输入框最小高度 36，弹层间距 4、圆角 8、内边距 5。列表项至少 34 逻辑像素，最多同时显示 10 项，空间不足时向上展开或减少行数。可调用 setMaxVisibleItems 调低上限。滚轮只在展开后浏览列表，长文本悬停查看。对勾表示已确认的值，方向键浏览、Enter 确认、Esc 取消。默认关闭阴影，shadow=True 允许系统阴影，实际效果取决于平台。SpinBox 保留原生步进与键盘行为，手绘加减标记。其他控件优先用 Qt 原生功能。

页面导航、布局、品牌色由产品决定。修改全局选择器时复查弹窗、嵌套输入框和禁用态。展示程序的侧栏只属于展示程序。
