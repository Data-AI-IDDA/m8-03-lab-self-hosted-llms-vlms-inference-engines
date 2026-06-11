import matplotlib.pyplot as plt

labels = ["qwen2.5:0.5b", "llama3.2:3b"]
values = [66.7, 30.6]    

plt.figure(figsize=(7, 4))
plt.bar(labels, values)
plt.title("Local Model Speed Comparison")
plt.ylabel("Approx tokens/sec")
plt.xlabel("Model")
plt.tight_layout()
plt.savefig("image.png", dpi=150)
print("Saved image.png")
