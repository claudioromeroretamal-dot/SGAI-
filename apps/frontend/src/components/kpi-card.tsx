type Props = {
  title: string;
  value: string;
  detail: string;
};

export function KpiCard({ title, value, detail }: Props) {
  return (
    <article className="card">
      <small>{title}</small>
      <h3 style={{ margin: "0.4rem 0" }}>{value}</h3>
      <span className="badge">{detail}</span>
    </article>
  );
}
