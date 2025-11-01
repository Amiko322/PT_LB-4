import React, { useState } from 'react';
import { Form, Input, Button, Alert, Typography, Space } from 'antd';
import { UserOutlined, MailOutlined, EditOutlined } from '@ant-design/icons';

const { Title, Text } = Typography;

const FeedbackForm = () => {
  const [status, setStatus] = useState({ success: false, error: '' });

  const handleSubmit = (values) => {
    const { name, email, message } = values;

    if (!name) {
      setStatus({ success: false, error: 'Имя обязательно' });
      return;
    }

    if (!email || !/^\S+@\S+\.\S+$/.test(email)) {
      setStatus({ success: false, error: 'Некорректный email' });
      return;
    }

    if (!message || message.length < 10) {
      setStatus({
        success: false,
        error: 'Сообщение должно быть не короче 10 символов',
      });
      return;
    }

    setStatus({ success: true, error: '' });
  };

  return (
    <div style={{ maxWidth: 520, margin: '60px auto', padding: '0 16px' }}>
      <Space direction="vertical" size="middle" style={{ width: '100%' }}>
        <Title level={3} style={{ textAlign: 'center' }}>
          Свяжитесь с нами
        </Title>

        {status.success && (
          <Alert
            id="success-message"
            type="success"
            message="Форма успешно отправлена!"
            showIcon
          />
        )}

        {status.error && (
          <Alert
            id="error-message"
            type="error"
            message={status.error}
            showIcon
          />
        )}

        <Form
          layout="vertical"
          onFinish={handleSubmit}
          style={{
            marginTop: 8,
            background: '#fff',
            padding: 24,
            borderRadius: 8,
            boxShadow: '0 2px 8px rgba(0,0,0,0.1)',
          }}
        >
          <Form.Item label="Ваше имя" name="name">
            <Input
              id="name"
              prefix={<UserOutlined />}
              placeholder="Введите имя"
            />
          </Form.Item>

          <Form.Item label="Электронная почта" name="email">
            <Input
              id="email"
              prefix={<MailOutlined />}
              placeholder="email@example.com"
            />
          </Form.Item>

          <Form.Item label="Сообщение" name="message">
            <Input.TextArea
              id="message"
              prefix={<EditOutlined />}
              placeholder="Введите сообщение"
              rows={5}
            />
          </Form.Item>

          <Form.Item>
            <Button
              id="submit-btn"
              type="primary"
              htmlType="submit"
              block
              size="large"
            >
              Отправить сообщение
            </Button>
          </Form.Item>

          <Text
            type="secondary"
            style={{ display: 'block', textAlign: 'center', marginTop: 8 }}
          >
            Мы ответим вам в течение 24 часов
          </Text>
        </Form>
      </Space>
    </div>
  );
};

export default FeedbackForm;