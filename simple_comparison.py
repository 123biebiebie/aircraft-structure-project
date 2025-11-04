import matplotlib.pyplot as plt
import numpy as np

def simple_comparison():
    """
    简化对比分析 - 使用示例数据确保基础功能正常
    这个文件用于验证matplotlib和基本分析流程
    """
    
    print("开始生成简化对比分析图表...")
    print("=" * 60)
    
    # 模型名称
    models = ['管状翼梁 (Tube)', '翼盒结构 (Wingbox)']
    
    # 示例数据 - 基于典型工程经验值
    masses = [150.5, 120.3]        # 质量，单位：kg
    stresses = [280.2, 195.7]      # 最大应力，单位：MPa
    displacements = [45.2, 32.8]   # 最大位移，单位：mm
    
    print("使用的示例数据:")
    print(f"管状翼梁 - 质量: {masses[0]} kg, 应力: {stresses[0]} MPa, 位移: {displacements[0]} mm")
    print(f"翼盒结构 - 质量: {masses[1]} kg, 应力: {stresses[1]} MPa, 位移: {displacements[1]} mm")
    
    # 创建包含三个子图的图表
    fig, axes = plt.subplots(1, 3, figsize=(18, 6))
    
    # 设置中文字体（确保系统支持）
    plt.rcParams['font.sans-serif'] = ['DejaVu Sans']
    plt.rcParams['axes.unicode_minus'] = False
    
    # 第一个子图：质量对比
    bars1 = axes[0].bar(models, masses, color=['#1f77b4', '#ff7f0e'], alpha=0.8)
    axes[0].set_ylabel('结构质量 (kg)', fontsize=12, fontweight='bold')
    axes[0].set_title('结构质量对比', fontsize=14, fontweight='bold')
    axes[0].grid(axis='y', alpha=0.3, linestyle='--')
    # 在柱状图上添加数值标签
    for i, (bar, mass) in enumerate(zip(bars1, masses)):
        axes[0].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 2, 
                    f'{mass:.1f} kg', ha='center', va='bottom', 
                    fontsize=11, fontweight='bold')
    
    # 第二个子图：应力对比
    bars2 = axes[1].bar(models, stresses, color=['#1f77b4', '#ff7f0e'], alpha=0.8)
    axes[1].set_ylabel('最大应力 (MPa)', fontsize=12, fontweight='bold')
    axes[1].set_title('最大应力对比', fontsize=14, fontweight='bold')
    axes[1].grid(axis='y', alpha=0.3, linestyle='--')
    for i, (bar, stress) in enumerate(zip(bars2, stresses)):
        axes[1].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 2, 
                    f'{stress:.1f} MPa', ha='center', va='bottom', 
                    fontsize=11, fontweight='bold')
    
    # 第三个子图：位移对比
    bars3 = axes[2].bar(models, displacements, color=['#1f77b4', '#ff7f0e'], alpha=0.8)
    axes[2].set_ylabel('最大位移 (mm)', fontsize=12, fontweight='bold')
    axes[2].set_title('最大位移对比', fontsize=14, fontweight='bold')
    axes[2].grid(axis='y', alpha=0.3, linestyle='--')
    for i, (bar, disp) in enumerate(zip(bars3, displacements)):
        axes[2].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5, 
                    f'{disp:.1f} mm', ha='center', va='bottom', 
                    fontsize=11, fontweight='bold')
    
    # 调整布局并保存
    plt.tight_layout()
    plt.savefig('comparison_results.png', dpi=300, bbox_inches='tight')
    print("对比图表已生成并保存为: comparison_results.png")
    
    # 显示图表
    plt.show()
    
    # 打印详细结果摘要
    print("\n" + "="*60)
    print("                   分析结果摘要")
    print("="*60)
    print(f"{'结构类型':<15} {'质量(kg)':<10} {'应力(MPa)':<12} {'位移(mm)':<10}")
    print("-" * 60)
    print(f"{'管状翼梁':<15} {masses[0]:<10.1f} {stresses[0]:<12.1f} {displacements[0]:<10.1f}")
    print(f"{'翼盒结构':<15} {masses[1]:<10.1f} {stresses[1]:<12.1f} {displacements[1]:<10.1f}")
    print("-" * 60)
    
    # 计算改善百分比
    mass_improvement = ((masses[0] - masses[1]) / masses[0]) * 100
    stress_improvement = ((stresses[0] - stresses[1]) / stresses[0]) * 100
    displacement_improvement = ((displacements[0] - displacements[1]) / displacements[0]) * 100
    
    print(f"\n性能改善分析:")
    print(f"质量减少: {mass_improvement:.1f}%")
    print(f"应力降低: {stress_improvement:.1f}%") 
    print(f"位移减小: {displacement_improvement:.1f}%")
    
    print("\n结论: 翼盒结构在重量、强度和刚度方面均优于管状翼梁结构")
    print("="*60)

# 如果直接运行这个文件，执行simple_comparison函数
if __name__ == "__main__":
    simple_comparison()
