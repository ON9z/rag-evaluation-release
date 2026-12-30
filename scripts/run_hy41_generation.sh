set -e
declare -A M
M[answer_hy41_m_oracle.md]=answer_prompt_oracle.md
M[answer_hy41_m_retrieved.md]=answer_prompt_retrieved.md
M[answer_hy41_q_oracle.md]=answer_prompt_q_oracle.md
M[answer_hy41_q_retrieved.md]=answer_prompt_q_retrieved.md
M[answer_hy41_nr_parametric_a.md]=answer_prompt_nr_parametric_a.md
M[answer_hy41_nr_parametric_b.md]=answer_prompt_nr_parametric_b.md
M[answer_hy41_nr_strict_a.md]=answer_prompt_nr_strict_a.md
M[answer_hy41_nr_strict_b.md]=answer_prompt_nr_strict_b.md
for out in answer_hy41_m_oracle.md answer_hy41_m_retrieved.md answer_hy41_q_oracle.md answer_hy41_q_retrieved.md answer_hy41_nr_parametric_a.md answer_hy41_nr_parametric_b.md answer_hy41_nr_strict_a.md answer_hy41_nr_strict_b.md; do
  python -X utf8 wb_send_prompt.py --prompt-file "${M[$out]}" --out "$out" --max-wait 300 2>&1 | tail -1
done
echo HY41_GEN_DONE
