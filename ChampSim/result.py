import matplotlib.pyplot as plt
import numpy as np

# 数据准备
prefetchers = ['No Prefetcher', 'BO', 'STMS', 'ISB', 'Voyager']

# IPC数据 (基于您的模拟结果)
ipc_values = [1.00746, 1.00978, 1.01283, 1.01642, 1.03278]

# 准确率数据 (基于您的模拟结果)
accuracy_values = [0, 28.0, 38.6, 49.6, 70.0]  # 百分比

# IPC提升相对于无预取器
ipc_improvement = [(ipc - 1.00746) / 1.00746 * 100 for ipc in ipc_values]

# 创建图形
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

# 设置全局样式
plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['font.size'] = 10

# 颜色设置
colors = ['#808080', '#FF6B6B', '#4ECDC4', '#45B7D1', '#FFD166']

# 子图1: IPC对比
x = np.arange(len(prefetchers))
width = 0.6

bars1 = ax1.bar(x, ipc_values, width, color=colors, edgecolor='black', linewidth=1)

# 在柱子上方添加数值
for i, (bar, ipc) in enumerate(zip(bars1, ipc_values)):
    height = bar.get_height()
    ax1.text(bar.get_x() + bar.get_width()/2., height + 0.001,
            f'{ipc:.4f}',
            ha='center', va='bottom',
            fontsize=9, fontweight='bold')

# 设置图表属性
ax1.set_xlabel('Prefetcher', fontsize=12, fontweight='bold')
ax1.set_ylabel('IPC', fontsize=12, fontweight='bold')
ax1.set_title('IPC Comparison of Different Prefetchers', fontsize=14, fontweight='bold', pad=15)
ax1.set_xticks(x)
ax1.set_xticklabels(prefetchers, fontsize=11)
ax1.set_ylim(1.006, 1.033)

# 添加网格
ax1.yaxis.grid(True, linestyle='--', alpha=0.75)
ax1.set_axisbelow(True)

# 添加参考线
ax1.axhline(y=1.00746, color='gray', linestyle='--', alpha=0.5, linewidth=1)

# 子图2: 准确率对比
bars2 = ax2.bar(x, accuracy_values, width, color=colors, edgecolor='black', linewidth=1)

# 在柱子上方添加数值
for i, (bar, accuracy) in enumerate(zip(bars2, accuracy_values)):
    height = bar.get_height()
    ax2.text(bar.get_x() + bar.get_width()/2., height + 0.5,
            f'{accuracy:.1f}%',
            ha='center', va='bottom',
            fontsize=9, fontweight='bold')

# 设置图表属性
ax2.set_xlabel('Prefetcher', fontsize=12, fontweight='bold')
ax2.set_ylabel('Accuracy (%)', fontsize=12, fontweight='bold')
ax2.set_title('Accuracy Comparison of Different Prefetchers', fontsize=14, fontweight='bold', pad=15)
ax2.set_xticks(x)
ax2.set_xticklabels(prefetchers, fontsize=11)
ax2.set_ylim(0, 75)

# 添加网格
ax2.yaxis.grid(True, linestyle='--', alpha=0.7)
ax2.set_axisbelow(True)

# 移除上、右边框
for ax in [ax1, ax2]:
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)

# 调整布局
plt.tight_layout()

# 保存图像
plt.savefig('prefetcher_comparison.png', dpi=300, bbox_inches='tight', facecolor='white')

# 显示图像
plt.show()

# 打印详细数据表格
print("=" * 70)
print("Prefetcher Performance Comparison Summary")
print("=" * 70)
print(f"{'Prefetcher':<20} {'IPC':<10} {'IPC Improvement':<15} {'Accuracy':<10}")
print("-" * 70)
for i, prefetcher in enumerate(prefetchers):
    print(f"{prefetcher:<20} {ipc_values[i]:<10.5f} {ipc_improvement[i]:<15.3f}% {accuracy_values[i]:<10.1f}%")

print("=" * 70)

# 创建性能排序图
fig, (ax3, ax4) = plt.subplots(1, 2, figsize=(14, 6))

# 按IPC排序
sorted_by_ipc = sorted(zip(prefetchers, ipc_values, ipc_improvement), key=lambda x: x[1], reverse=True)
sorted_prefetchers = [x[0] for x in sorted_by_ipc]
sorted_ipc = [x[1] for x in sorted_by_ipc]
sorted_ipc_improvement = [x[2] for x in sorted_by_ipc]

# 子图3: IPC排序
x_sorted = np.arange(len(sorted_prefetchers))
bars3 = ax3.bar(x_sorted, sorted_ipc, width,
                color=[colors[prefetchers.index(p)] for p in sorted_prefetchers],
                edgecolor='black', linewidth=1)

for i, (bar, ipc) in enumerate(zip(bars3, sorted_ipc)):
    height = bar.get_height()
    ax3.text(bar.get_x() + bar.get_width()/2., height + 0.0005,
            f'{ipc:.4f}\n(+{sorted_ipc_improvement[i]:.3f}%)',
            ha='center', va='bottom',
            fontsize=9)

ax3.set_xlabel('Prefetcher (Sorted by IPC)', fontsize=12, fontweight='bold')
ax3.set_ylabel('IPC', fontsize=12, fontweight='bold')
ax3.set_title('Prefetchers Ranked by IPC Performance', fontsize=14, fontweight='bold', pad=15)
ax3.set_xticks(x_sorted)
ax3.set_xticklabels(sorted_prefetchers, fontsize=11)
ax3.set_ylim(1.006, 1.018)
ax3.yaxis.grid(True, linestyle='--', alpha=0.7)
ax3.set_axisbelow(True)

# 按准确率排序
sorted_by_acc = sorted(zip(prefetchers, accuracy_values), key=lambda x: x[1], reverse=True)
sorted_prefetchers_acc = [x[0] for x in sorted_by_acc]
sorted_acc = [x[1] for x in sorted_by_acc]

# 子图4: 准确率排序
bars4 = ax4.bar(range(len(sorted_prefetchers_acc)), sorted_acc, width,
                color=[colors[prefetchers.index(p)] for p in sorted_prefetchers_acc],
                edgecolor='black', linewidth=1)

for i, (bar, acc) in enumerate(zip(bars4, sorted_acc)):
    height = bar.get_height()
    ax4.text(bar.get_x() + bar.get_width()/2., height + 0.5,
            f'{acc:.1f}%',
            ha='center', va='bottom',
            fontsize=9, fontweight='bold')

ax4.set_xlabel('Prefetcher (Sorted by Accuracy)', fontsize=12, fontweight='bold')
ax4.set_ylabel('Accuracy (%)', fontsize=12, fontweight='bold')
ax4.set_title('Prefetchers Ranked by Accuracy', fontsize=14, fontweight='bold', pad=15)
ax4.set_xticks(range(len(sorted_prefetchers_acc)))
ax4.set_xticklabels(sorted_prefetchers_acc, fontsize=11)
ax4.set_ylim(0, 55)
ax4.yaxis.grid(True, linestyle='--', alpha=0.7)
ax4.set_axisbelow(True)

# 移除边框
for ax in [ax3, ax4]:
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)

plt.tight_layout()
plt.savefig('prefetcher_ranking.png', dpi=300, bbox_inches='tight', facecolor='white')
plt.show()

# 创建综合分析图
fig, ax5 = plt.subplots(figsize=(10, 8))

# 散点图：准确率 vs IPC提升
scatter = ax5.scatter(accuracy_values[1:], ipc_improvement[1:],
                      s=200, c=colors[1:], edgecolors='black', linewidth=2, alpha=0.8)

# 添加标签
for i, prefetcher in enumerate(prefetchers[1:]):
    ax5.annotate(prefetcher,
                (accuracy_values[i+1], ipc_improvement[i+1]),
                xytext=(5, 5), textcoords='offset points',
                fontsize=11, fontweight='bold')

# 添加趋势线
z = np.polyfit(accuracy_values[1:], ipc_improvement[1:], 1)
p = np.poly1d(z)
x_trend = np.linspace(min(accuracy_values[1:]), max(accuracy_values[1:]), 100)
ax5.plot(x_trend, p(x_trend), "r--", alpha=0.5, linewidth=1.5, label='Trend Line')

# 设置图表属性
ax5.set_xlabel('Accuracy (%)', fontsize=13, fontweight='bold')
ax5.set_ylabel('IPC Improvement (%)', fontsize=13, fontweight='bold')
ax5.set_title('Accuracy vs IPC Improvement: Prefetcher Performance',
              fontsize=15, fontweight='bold', pad=20)
ax5.grid(True, linestyle='--', alpha=0.5)
ax5.set_axisbelow(True)

# 添加象限标注
ax5.axvline(x=30, color='gray', linestyle=':', alpha=0.5)
ax5.axhline(y=0.4, color='gray', linestyle=':', alpha=0.5)

# 添加象限标签
ax5.text(15, 0.6, 'Low Acc\nLow IPC', fontsize=10, ha='center', va='center',
         bbox=dict(boxstyle="round,pad=0.3", facecolor='lightgray', alpha=0.5))
ax5.text(45, 0.6, 'High Acc\nLow IPC', fontsize=10, ha='center', va='center',
         bbox=dict(boxstyle="round,pad=0.3", facecolor='lightgray', alpha=0.5))
ax5.text(15, 0.9, 'Low Acc\nHigh IPC', fontsize=10, ha='center', va='center',
         bbox=dict(boxstyle="round,pad=0.3", facecolor='lightgray', alpha=0.5))
ax5.text(45, 0.9, 'High Acc\nHigh IPC', fontsize=10, ha='center', va='center',
         bbox=dict(boxstyle="round,pad=0.3", facecolor='lightgray', alpha=0.5))

# 添加图例
ax5.legend(['Trend Line'], loc='upper left')

plt.tight_layout()
plt.savefig('accuracy_vs_ipc_scatter.png', dpi=300, bbox_inches='tight', facecolor='white')
plt.show()