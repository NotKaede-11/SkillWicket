---
name: colab-long-training
description: Run multi-hour resumable GPU training (PyTorch, QLoRA, neural nets) on Google Colab Pro (A100, G4, L4) with Google Drive checkpoints. Skip for quick notebooks or Kaggle GPU runs.
---

# Google Colab Pro Long-Running GPU Training

Use this workflow for multi-hour resumable GPU training jobs on Google Colab Pro (`A100`, `G4`, `L4`) with durable Google Drive checkpoints.

## Verified Rules & Pitfalls

1. **CPU-only pre-staging:** Download multi-GB datasets to Google Drive on a cheap CPU runtime first, then copy `Drive -> local NVMe` once on GPU boot. Never burn high-cost GPU Compute Units downloading datasets.
2. **Keep long runs in a normal user browser tab:** Never host multi-hour Colab Pro sessions inside an agent-managed automation tab — MCP reconnects or tab-group cleanup can close the tab or trigger `Leave site?`. Run long Colab jobs in a normal user-opened browser tab with system sleep disabled while plugged in.
3. **Prevent multi-GB browser RAM bloat:** Filter `\r` ANSI mid-epoch/mid-step progress bars out of notebook stdout (write raw logs to a `.log` file and print only `1-2` summary lines per epoch or superbatch), and keep Colab's **Resources** side panel closed.
4. **Avoid hidden subprocess timeouts and stale VM output:** Set `timeout=None` on training subprocesses, auto-save resumable checkpoints periodically to Google Drive, and verify live execution with `nvidia-smi` (high GPU utilization) plus fresh resume logs — Colab displays stale saved cell text on newly allocated VMs.
5. **Compute Unit economics:** `L4` is often roughly `25%` cheaper per unit of work than `A100` when wall-clock speed is not urgent; top-tier GPU availability typically peaks during regional off-peak hours.
