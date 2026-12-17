# V1 observed-output replay revalidation after V2 observation metadata change

The read-only six-team V1 replay was rerun after adding optional observation quality flags to the shared `ObservationRecord` contract. All **42/42 frozen team fields matched exactly** across six teams. The historical result file was not rewritten and retains SHA-256 `0445D14A85AC30F96222E9AA6AC8B18ABB9D0F6BD09A0BBCC1ECEC2327B37117`.

This confirms V1 output compatibility for the frozen observed-output replay; it does not establish prediction validity. Full command output is summarized in the companion machine-readable JSON.
