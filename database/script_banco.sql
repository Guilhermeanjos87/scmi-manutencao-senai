CREATE TABLE IF NOT EXISTS equipamentos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    codigo_patrimonio TEXT NOT NULL UNIQUE,
    nome TEXT NOT NULL,
    setor TEXT NOT NULL,
    status TEXT NOT NULL
);

INSERT OR IGNORE INTO equipamentos (codigo_patrimonio, nome, setor, status) VALUES
('MAQ-001', 'Torno CNC Romi', 'Usinagem', 'Operacional'),
('MAQ-002', 'Prensa Hidráulica 100T', 'Estamparia', 'Em Manutenção'),
('MAQ-003', 'Fresadora Ferramenteira', 'Usinagem', 'Operacional');