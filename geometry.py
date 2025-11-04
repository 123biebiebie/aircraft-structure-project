import numpy as np

def create_wing_geometry():
    """
    创建机翼几何定义
    基于CRM（Common Research Model）标准研究机翼
    """
    mesh_dict = {
        'num_y': 7,           # 展向节点数
        'num_x': 3,           # 弦向节点数
        'wing_type': 'CRM',   # 使用CRM标准研究机翼
        'symmetry': True,     # 对称模型（半机翼）
        'span': 10.0,         # 翼展（米）
        'root_chord': 2.0,    # 根弦长（米）
        'chord_cos_spacing': 0.5,  # 弦向节点分布
        'span_cos_spacing': 0.5,   # 展向节点分布
    }
    return mesh_dict

def create_material_properties():
    """
    定义材料属性 - 使用铝合金材料
    """
    material = {
        'E': 70e9,           # 弹性模量 (Pa) - 铝合金
        'G': 30e9,           # 剪切模量 (Pa)
        'yield': 350e6,      # 屈服强度 (Pa)
        'mrho': 2700,        # 材料密度 (kg/m^3)
    }
    return material

def create_airfoil_data():
    """
    创建翼型数据 - 简化的CRM翼型
    """
    airfoil_data = {
        'data_x_upper': np.array([0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]),
        'data_x_lower': np.array([0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]),
        'data_y_upper': np.array([0.0, 0.05, 0.08, 0.1, 0.12, 0.13, 0.12, 0.1, 0.08, 0.05, 0.0]),
        'data_y_lower': np.array([0.0, -0.05, -0.08, -0.1, -0.12, -0.13, -0.12, -0.1, -0.08, -0.05, 0.0]),
    }
    return airfoil_data

def create_load_conditions():
    """
    创建载荷条件 - 正常飞行状态
    """
    loads = {
        'load_factor': 1.0,   # 载荷因子 - 正常飞行状态
        'point_masses': np.zeros((7, 6)),  # 7个节点的6自由度载荷
        'point_masses_location': np.zeros((7, 3))  # 载荷位置
    }
    return loads
