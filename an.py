import numpy as np
import matplotlib.pyplot as plt

N = 10
DIM = 2**N
X = np.array([[0, 1], [1, 0]])
Z = np.diag([1, -1])


def site_op(op, i):
    return np.kron(np.kron(np.eye(2**i), op), np.eye(2**(N - i - 1)))


def hamiltonian(hx, hz):
    zs = [site_op(Z, i) for i in range(N)]
    h = -sum(zs[i] @ zs[i + 1] for i in range(N - 1))
    return h - sum(hx * site_op(X, i) + hz * zs[i] for i in range(N))


def entropy(psi):
    """Von Neumann entropy (nats) of the left half."""
    s = np.linalg.svd(psi.reshape(2**(N // 2), -1), compute_uv=False)
    p = s**2
    p = p[p > 1e-14]
    return -np.sum(p * np.log(p))


def run(hx, hz, times):
    e, v = np.linalg.eigh(hamiltonian(hx, hz))
    # initial product state: every spin along +y
    one = np.array([1, 1j]) / np.sqrt(2)
    psi0 = one
    for _ in range(N - 1):
        psi0 = np.kron(psi0, one)
    coeff = v.conj().T @ psi0
    s = [entropy(v @ (np.exp(-1j * e * t) * coeff)) for t in times]

    z_diag = [np.diag(site_op(Z, i)) for i in range(N)]
    otoc = []
    for t in times:
        u = (v * np.exp(-1j * e * t)) @ v.conj().T
        row = []
        for i in range(1, N):
            w = (u.conj().T * z_diag[i]) @ u            # Z_i(t)
            wv = w * z_diag[0]                          # W V
            row.append(1 - np.real(np.sum(wv * wv.T)) / DIM)
        otoc.append(row)
    return np.array(s), np.array(otoc)


def main():
    times = np.linspace(0, 12, 61)
    page = N / 2 * np.log(2) - 0.5
    models = {"Chaotic": (-1.05, 0.5), "Integrable": (-1.05, 0.0)}
    fig, ax = plt.subplots(1, 3, figsize=(17, 4.5))
    for k, (name, (hx, hz)) in enumerate(models.items()):
        s, c = run(hx, hz, times)
        late = times > 8
        print(f"{name:11s} late-time entropy {s[late].mean():.2f} "
              f"(Page {page:.2f}), far-end OTOC {c[late, -1].mean():.2f}")
        ax[0].plot(times, s, label=name)
        ax[k + 1].imshow(c, aspect="auto", origin="lower", vmin=0, vmax=2,
                         extent=[1, N, 0, times[-1]])
        ax[k + 1].set(title=f"{name}: 1 - OTOC", xlabel="Site", ylabel="Time")
    ax[0].axhline(page, ls="--", color="k", label="Page value")
    ax[0].set(xlabel="Time", ylabel="Half-chain entropy")
    ax[0].legend()
    fig.tight_layout()
    fig.savefig("scrambling_results.png", dpi=150)
    plt.show()


if __name__ == "__main__":
    main()
