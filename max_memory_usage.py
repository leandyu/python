import torch
import gc

print("=== MPS 内存分配演示（适配版） ===\n")

if not torch.backends.mps.is_available():
    print("❌ MPS 后端不可用！")
    exit()
else:
    print("✅ MPS 后端可用")

device = torch.device("mps")

print(f"\n--- 初始状态 ---")
print(f"当前已分配内存: {torch.mps.current_allocated_memory() / 1024 ** 3:.2f} GB")
print(f"Driver管理的内存: {torch.mps.driver_allocated_memory() / 1024 ** 3:.2f} GB")


# 根据你的Mac内存选择合适的大小
def get_safe_allocation_sizes():
    """返回适合不同内存配置的安全分配大小"""
    # 这些是累积分配，不是单次分配
    return {
        "8GB Mac": [1.0, 0.5],  # 总共分配1.5GB
        "16GB Mac": [2.0, 1.0],  # 总共分配3GB
        "24GB Mac": [4.0, 2.0],  # 总共分配6GB
        "32GB+ Mac": [8.0, 4.0]  # 总共分配12GB
    }


# 自动检测推荐大小（保守策略）
recommended_sizes = [2.0, 1.0]  # 默认使用16GB配置

try:
    # 第一次分配
    print(f"\n--- 分配 {recommended_sizes[0]}GB 张量后 ---")
    num_elements_1 = int(recommended_sizes[0] * (1024 ** 3) / 4)
    large_tensor_1 = torch.randn(num_elements_1, dtype=torch.float32, device=device)
    torch.mps.synchronize()

    print(f"当前已分配内存: {torch.mps.current_allocated_memory() / 1024 ** 3:.2f} GB")
    print(f"Driver管理的内存: {torch.mps.driver_allocated_memory() / 1024 ** 3:.2f} GB")

    # 第二次分配
    print(f"\n--- 再分配 {recommended_sizes[1]}GB 张量后 ---")
    num_elements_2 = int(recommended_sizes[1] * (1024 ** 3) / 4)
    large_tensor_2 = torch.randn(num_elements_2, dtype=torch.float32, device=device)
    torch.mps.synchronize()

    print(f"当前已分配内存: {torch.mps.current_allocated_memory() / 1024 ** 3:.2f} GB")
    print(f"Driver管理的内存: {torch.mps.driver_allocated_memory() / 1024 ** 3:.2f} GB")

except RuntimeError as e:
    print(f"❌ 分配失败: {e}")
    print("尝试使用更小的分配大小...")

    # 回退到更小的分配
    try:
        del large_tensor_1, large_tensor_2
    except:
        pass
    gc.collect()
    torch.mps.synchronize()

    # 使用小尺寸重试
    small_sizes = [1.0, 0.5]
    print(f"\n--- 使用小尺寸重试: {small_sizes}GB ---")

    num_elements_1 = int(small_sizes[0] * (1024 ** 3) / 4)
    large_tensor_1 = torch.randn(num_elements_1, dtype=torch.float32, device=device)
    torch.mps.synchronize()
    print(f"第一次分配后: {torch.mps.current_allocated_memory() / 1024 ** 3:.2f} GB")

finally:
    # 清理
    print(f"\n--- 清理内存 ---")
    try:
        del large_tensor_1, large_tensor_2
    except:
        pass
    gc.collect()
    torch.mps.synchronize()
    print(f"清理后内存: {torch.mps.current_allocated_memory() / 1024 ** 3:.2f} GB")


def find_memory_limit():
    """找出你的Mac实际能分配多少GPU内存"""
    print("\n=== 寻找内存分配极限 ===\n")

    device = torch.device("mps")
    tensors = []
    allocated_total = 0

    # 从1GB开始，逐步增加
    test_sizes = [1, 2, 4, 8, 12, 16, 20, 24, 28, 32]  # GB

    for size_gb in test_sizes:
        try:
            print(f"尝试分配 {size_gb}GB...", end=" ")
            num_elements = int(size_gb * (1024 ** 3) / 4)
            tensor = torch.randn(num_elements, dtype=torch.float32, device=device)
            torch.mps.synchronize()

            tensors.append(tensor)
            allocated_total = torch.mps.current_allocated_memory() / 1024 ** 3
            print(f"✅ 成功，总计已分配: {allocated_total:.1f}GB")

        except RuntimeError as e:
            print(f"❌ 失败: {e}")
            break

    print(f"\n🎯 你的Mac MPS最大可分配: {allocated_total:.1f}GB")

    # 清理
    del tensors
    gc.collect()
    torch.mps.synchronize()


# 运行极限测试
find_memory_limit()