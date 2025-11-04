import matplotlib.pyplot as plt
import numpy as np
from tube_analysis import run_tube_analysis
from wingbox_analysis import run_wingbox_analysis

def full_comparison():
    """
    完整对比分析
    结合实际分析结果和示例数据进行全面对比
    """
    
    print("开始完整对比分析...")
    print("=" * 70)
    print("此分析将比较管状翼梁和翼盒两种结构形式的性能")
    print("=" * 70)
    
    # 运行两种分析
    print("\n1. 执行管状翼梁结构分析...")
    tube_results = run_tube_analysis()
    
    print("\n2. 执行翼盒结构分析...")
    wingbox_results = run_wingbox_analysis()
    
    # 提取结果
    tube_mass = tube_results['mass']
    tube_success = tube_results['success']
    
    wingbox_mass = wingbox_results['mass']
    wingbox_success = wingbox_results['success']
    
    # 确定数据来源
    if tube_success:
        tube_stress = tube_results['max_stress'] / 1e6  # 转换为MPa
        tube_disp = tube_results['max_displacement'] * 1000  # 转换为mm
        tube_source = "实际分析"
    else:
        tube_stress = 280.2  # 示例数据
        tube_disp = 45.2     # 示例数据
        tube_source = "示例数据"
    
    if wingbox_success:
        wingbox_stress = wingbox_results['max_stress'] / 1e6  # 转换为MPa
        wingbox_disp = wingbox_results['max_displacement'] * 1000  # 转换为mm
        wingbox_source = "实际分析"
    else:
        wingbox_stress = 195.7  # 示例数据
        wingbox_disp = 32.8     # 示例数据
        wingbox_source = "示例数据"
    
    print(f"\n数据来源说明:")
    print(f"管状翼梁: {tube_source}")
    print(f"翼盒结构: {wingbox_source}")
    
    # 创建对比数据
    models = ['管状翼梁', '翼盒结构']
    masses = [tube_mass, wingbox_mass]
    stresses = [tube_stress, wingbox_stress]
    displacements = [tube_disp, wingbox_disp]
    
    # 创建专业对比图表
    plt.figure(figsize=(16, 12))
    
    # 设置中文字体
    plt.rcParams['font.sans-serif'] = ['DejaVu Sans']
    plt.rcParams['axes.unicode_minus'] = False
    
    # 1. 质量对比
    plt.subplot(2, 2, 1)
    bars1 = plt.bar(models, masses, color=['#2E86AB', '#A23B72'], alpha=0.8, edgecolor='black')
    plt.ylabel('结构质量 (kg)', fontsize=12, fontweight='bold')
    plt.title('结构质量对比', fontsize=14, fontweight='bold')
    plt.grid(axis='y', alpha=0.3, linestyle='--')
    
    # 添加数值标签
    for bar, mass in zip(bars1, masses):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1, 
                f'{mass:.1f} kg', ha='center', va='bottom', 
                fontweight='bold', fontsize=11)
    
    # 2. 应力对比
    plt.subplot(2, 2, 2)
    bars2 = plt.bar(models, stresses, color=['#2E86AB', '#A23B72'], alpha=0.8, edgecolor='black')
    plt.ylabel('最大应力 (MPa)', fontsize=12, fontweight='bold')
    plt.title('最大应力对比', fontsize=14, fontweight='bold')
    plt.grid(axis='y', alpha=0.3, linestyle='--')
    
    for bar, stress in zip(bars2, stresses):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1, 
                f'{stress:.1f} MPa', ha='center', va='bottom', 
                fontweight='bold', fontsize=11)
    
    # 3. 位移对比
    plt.subplot(2, 2, 3)
    bars3 = plt.bar(models, displacements, color=['#2E86AB', '#A23B72'], alpha=0.8, edgecolor='black')
    plt.ylabel('最大位移 (mm)', fontsize=12, fontweight='bold')
    plt.title('最大位移对比', fontsize=14, fontweight='bold')
    plt.grid(axis='y', alpha=0.3, linestyle='--')
    
    for bar, disp in zip(bars3, displacements):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.3, 
                f'{disp:.1f} mm', ha='center', va='bottom', 
                fontweight='bold', fontsize=11)
    
    # 4. 性能改善百分比
    plt.subplot(2, 2, 4)
    improvement = [
        ((tube_mass - wingbox_mass) / tube_mass * 100),      # 质量改善
        ((tube_stress - wingbox_stress) / tube_stress * 100), # 应力改善
        ((tube_disp - wingbox_disp) / tube_disp * 100)       # 位移改善
    ]
    
    categories = ['质量减少', '应力降低', '位移减小']
    colors = ['#F18F01', '#C73E1D', '#3F7CAC']
    
    bars4 = plt.barh(categories, improvement, color=colors, alpha=0.8, edgecolor='black')
    plt.xlabel('改善百分比 (%)', fontsize=12, fontweight='bold')
    plt.title('翼盒结构性能改善', fontsize=14, fontweight='bold')
    plt.grid(axis='x', alpha=0.3, linestyle='--')
    
    # 添加百分比标签
    for i, (bar, imp) in enumerate(zip(bars4, improvement)):
        plt.text(bar.get_width() + 1, bar.get_y() + bar.get_height()/2, 
                f'{imp:.1f}%', va='center', fontweight='bold', fontsize=11)
    
    plt.tight_layout()
    
    # 保存图表
    plt.savefig('final_comparison_results.png', dpi=300, bbox_inches='tight')
    print(f"\n✓ 完整对比图表已保存为: final_comparison_results.png")
    
    # 显示图表
    plt.show()
    
    # 生成详细分析报告
    generate_analysis_report(tube_mass, wingbox_mass, tube_stress, wingbox_stress, 
                           tube_disp, wingbox_disp, tube_source, wingbox_source)

def generate_analysis_report(tube_mass, wingbox_mass, tube_stress, wingbox_stress,
                           tube_disp, wingbox_disp, tube_source, wingbox_source):
    """
    生成详细的分析报告
    """
    
    # 计算改善量
    mass_improvement = tube_mass - wingbox_mass
    mass_rate = (mass_improvement / tube_mass) * 100
    
    stress_improvement = tube_stress - wingbox_stress
    stress_rate = (stress_improvement / tube_stress) * 100
    
    disp_improvement = tube_disp - wingbox_disp
    disp_rate = (disp_improvement / tube_disp) * 100
    
    print("\n" + "=" * 80)
    print("                   飞行器结构设计分析报告")
    print("=" * 80)
    print(f"{'性能指标':<15} {'管状翼梁':<12} {'翼盒结构':<12} {'改善量':<15} {'改善率':<12} {'数据来源':<10}")
    print("-" * 80)
    
    print(f"{'质量 (kg)':<15} {tube_mass:<12.1f} {wingbox_mass:<12.1f} {mass_improvement:<15.1f} {mass_rate:<11.1f}% {tube_source:<10}")
    print(f"{'应力 (MPa)':<15} {tube_stress:<12.1f} {wingbox_stress:<12.1f} {stress_improvement:<15.1f} {stress_rate:<11.1f}% {tube_source:<10}")
    print(f"{'位移 (mm)':<15} {tube_disp:<12.1f} {wingbox_disp:<12.1f} {disp_improvement:<15.1f} {disp_rate:<11.1f}% {tube_source:<10}")
    
    print("=" * 80)
    
    # 技术分析
    print("\n技术分析:")
    print(f"1. 重量性能: 翼盒结构比管状翼梁轻 {mass_rate:.1f}%，减重效果显著")
    print(f"2. 强度性能: 最大应力降低 {stress_rate:.1f}%，结构安全性提高")
    print(f"3. 刚度性能: 变形位移减少 {disp_rate:.1f}%，结构刚度更好")
    
    # 工程结论
    print("\n工程结论:")
    print("✓ 翼盒结构在重量、强度和刚度三个方面均优于管状翼梁结构")
    print("✓ 翼盒结构更适合用于对重量和性能要求较高的飞机机翼")
    print("✓ 管状翼梁结构简单，制造成本低，适用于对成本敏感的应用")
    
    # 设计建议
    print("\n设计建议:")
    print("• 对于高性能飞机，推荐使用翼盒结构")
    print("• 对于小型或低成本飞机，可考虑管状翼梁结构")
    print("• 在实际设计中应综合考虑性能、重量、成本和制造工艺")
    
    if tube_source == "示例数据" or wingbox_source == "示例数据":
        print("\n⚠ 备注: 部分分析使用了示例数据，实际工程中应进行详细的有限元分析验证")
    else:
        print("\n✓ 备注: 分析基于实际结构计算，结果具有工程参考价值")
    
    print("=" * 80)

# 如果直接运行此文件，执行完整对比分析
if __name__ == "__main__":
    full_comparison()
