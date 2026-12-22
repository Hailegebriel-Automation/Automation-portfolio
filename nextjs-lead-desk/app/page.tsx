"use client";

import { FormEvent, useEffect, useMemo, useState } from "react";

type Status = "New" | "Qualified" | "Contacted" | "Converted";
type Lead = {
  id: string;
  name: string;
  email: string;
  company: string;
  source: string;
  status: Status;
  createdAt: string;
};

const STORAGE_KEY = "lead-desk-records-v1";
const initialLeads: Lead[] = [
  { id: "ld-1001", name: "Maya Chen", email: "maya@northstar.io", company: "Northstar Studio", source: "Website", status: "Qualified", createdAt: "2026-12-18" },
  { id: "ld-1002", name: "Daniel Brooks", email: "daniel@brightpath.co", company: "BrightPath", source: "Referral", status: "New", createdAt: "2026-12-19" },
  { id: "ld-1003", name: "Amina Yusuf", email: "amina@fieldwork.org", company: "Fieldwork", source: "LinkedIn", status: "Contacted", createdAt: "2026-12-20" },
  { id: "ld-1004", name: "Leo Martin", email: "leo@orbitlabs.dev", company: "Orbit Labs", source: "Website", status: "Converted", createdAt: "2026-12-21" },
];

const statuses: Status[] = ["New", "Qualified", "Contacted", "Converted"];

export default function Home() {
  const [leads, setLeads] = useState<Lead[]>(initialLeads);
  const [ready, setReady] = useState(false);
  const [query, setQuery] = useState("");
  const [filter, setFilter] = useState<"All" | Status>("All");
  const [formOpen, setFormOpen] = useState(false);
  const [formError, setFormError] = useState("");
  const [form, setForm] = useState({ name: "", email: "", company: "", source: "Website" });

  useEffect(() => {
    try {
      const saved = localStorage.getItem(STORAGE_KEY);
      if (saved) setLeads(JSON.parse(saved) as Lead[]);
    } catch {
      // Keep the in-memory starter records if stored data is unavailable.
    }
    setReady(true);
  }, []);

  useEffect(() => {
    if (ready) localStorage.setItem(STORAGE_KEY, JSON.stringify(leads));
  }, [leads, ready]);

  const visibleLeads = useMemo(() => {
    const needle = query.trim().toLowerCase();
    return leads.filter((lead) => {
      const matchesStatus = filter === "All" || lead.status === filter;
      const matchesQuery = !needle || [lead.name, lead.email, lead.company].some((value) => value.toLowerCase().includes(needle));
      return matchesStatus && matchesQuery;
    });
  }, [leads, query, filter]);

  const counts = useMemo(() => ({
    total: leads.length,
    fresh: leads.filter((lead) => lead.status === "New").length,
    qualified: leads.filter((lead) => lead.status === "Qualified").length,
    converted: leads.filter((lead) => lead.status === "Converted").length,
  }), [leads]);

  function addLead(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const name = form.name.trim();
    const email = form.email.trim().toLowerCase();
    if (!name || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
      setFormError("Enter a contact name and a valid email address.");
      return;
    }
    if (leads.some((lead) => lead.email.toLowerCase() === email)) {
      setFormError("A lead with this email already exists.");
      return;
    }
    setLeads((current) => [{
      id: crypto.randomUUID(),
      name,
      email,
      company: form.company.trim() || "Not provided",
      source: form.source,
      status: "New",
      createdAt: new Date().toISOString().slice(0, 10),
    }, ...current]);
    setForm({ name: "", email: "", company: "", source: "Website" });
    setFormError("");
    setFormOpen(false);
  }

  function updateStatus(id: string, status: Status) {
    setLeads((current) => current.map((lead) => lead.id === id ? { ...lead, status } : lead));
  }

  function deleteLead(id: string) {
    setLeads((current) => current.filter((lead) => lead.id !== id));
  }

  return (
    <main className="shell">
      <aside className="sidebar">
        <div className="brand"><span className="brand-mark">L</span><span>Lead Desk</span></div>
        <div className="nav-label">WORKSPACE</div>
        <a className="nav-item active" href="#overview">▦ <span>Overview</span></a>
        <a className="nav-item" href="#pipeline">◎ <span>Lead pipeline</span></a>
        <div className="sidebar-bottom"><div className="avatar">HA</div><div><strong>Workspace</strong><small>Sales operations</small></div></div>
      </aside>

      <section className="main">
        <header className="topbar"><div><span className="eyebrow">WORKSPACE / OVERVIEW</span><h1>Good work starts with a clear pipeline.</h1><p>Track incoming opportunities and keep every next step visible.</p></div><button className="primary" onClick={() => setFormOpen(true)}>＋ Add lead</button></header>

        <section className="metrics" id="overview">
          <article className="metric"><span>Total leads</span><strong>{counts.total}</strong><small>Across your pipeline</small></article>
          <article className="metric"><span>New leads</span><strong>{counts.fresh}</strong><small>Awaiting first review</small></article>
          <article className="metric"><span>Qualified</span><strong>{counts.qualified}</strong><small>Ready for follow-up</small></article>
          <article className="metric"><span>Converted</span><strong>{counts.converted}</strong><small>Won opportunities</small></article>
        </section>

        <section className="panel" id="pipeline">
          <div className="panel-heading"><div><h2>Lead pipeline</h2><p>Manage contacts, sources, and current status.</p></div><span className="record-count">{visibleLeads.length} records</span></div>
          <div className="toolbar"><label className="search">⌕ <input value={query} onChange={(event) => setQuery(event.target.value)} placeholder="Search name, email, company" /></label><select aria-label="Filter by status" value={filter} onChange={(event) => setFilter(event.target.value as "All" | Status)}><option value="All">All statuses</option>{statuses.map((status) => <option key={status}>{status}</option>)}</select></div>
          <div className="table-wrap"><table><thead><tr><th>CONTACT</th><th>COMPANY</th><th>SOURCE</th><th>DATE ADDED</th><th>STATUS</th><th aria-label="Actions"></th></tr></thead><tbody>
            {visibleLeads.map((lead) => <tr key={lead.id}><td><div className="contact"><span className="contact-avatar">{lead.name.split(" ").map((part) => part[0]).slice(0, 2).join("")}</span><div><strong>{lead.name}</strong><small>{lead.email}</small></div></div></td><td>{lead.company}</td><td>{lead.source}</td><td>{lead.createdAt}</td><td><select className={`status status-${lead.status.toLowerCase()}`} aria-label={`Status for ${lead.name}`} value={lead.status} onChange={(event) => updateStatus(lead.id, event.target.value as Status)}>{statuses.map((status) => <option key={status}>{status}</option>)}</select></td><td><button className="icon-button" aria-label={`Delete ${lead.name}`} onClick={() => deleteLead(lead.id)}>×</button></td></tr>)}
            {visibleLeads.length === 0 && <tr><td colSpan={6} className="empty">No leads match your search. Try another term or add a lead.</td></tr>}
          </tbody></table></div>
        </section>
        <footer>Lead Desk <span>·</span> A focused workspace for better follow-up.</footer>
      </section>

      {formOpen && <div className="modal-backdrop" role="presentation" onMouseDown={(event) => { if (event.target === event.currentTarget) setFormOpen(false); }}><section className="modal" role="dialog" aria-modal="true" aria-labelledby="modal-title"><div className="modal-heading"><div><span className="eyebrow">NEW CONTACT</span><h2 id="modal-title">Add a lead</h2></div><button className="icon-button" aria-label="Close dialog" onClick={() => setFormOpen(false)}>×</button></div><form onSubmit={addLead}><label>Contact name<input autoFocus value={form.name} onChange={(event) => setForm({ ...form, name: event.target.value })} placeholder="e.g. Taylor Morgan" /></label><label>Email address<input type="email" value={form.email} onChange={(event) => setForm({ ...form, email: event.target.value })} placeholder="taylor@company.com" /></label><label>Company<input value={form.company} onChange={(event) => setForm({ ...form, company: event.target.value })} placeholder="Company name" /></label><label>Lead source<select value={form.source} onChange={(event) => setForm({ ...form, source: event.target.value })}><option>Website</option><option>Referral</option><option>LinkedIn</option><option>Other</option></select></label>{formError && <p className="form-error" role="alert">{formError}</p>}<div className="form-actions"><button type="button" className="secondary" onClick={() => setFormOpen(false)}>Cancel</button><button className="primary" type="submit">Save lead</button></div></form></section></div>}
    </main>
  );
}
